using System;
using Atlasiv.Core.Replay;
using Atlasiv.Core.Time;
using Xunit;

namespace Atlasiv.Core.Tests.Replay;

/// <summary>
/// The canonical byte format (spec section 11: fixed field order, little-endian integers) and the
/// two hashes, pinned to literal bytes and published test vectors so every platform must agree.
/// </summary>
public sealed class CanonicalWriterTests
{
    [Fact]
    public void Integers_are_written_little_endian_at_their_full_width()
    {
        var writer = new CanonicalWriter();
        writer.WriteByte(0xAB);
        writer.WriteBoolean(true);
        writer.WriteBoolean(false);
        writer.WriteInt32(-2);
        writer.WriteUInt32(0x01020304);
        writer.WriteInt64(0x0102030405060708);
        writer.WriteUInt64(0xF0E0D0C0B0A09080);

        Assert.Equal(
            Bytes("AB 01 00 FEFFFFFF 04030201 0807060504030201 8090A0B0C0D0E0F0"),
            writer.ToArray());
    }

    [Fact]
    public void A_128_bit_integer_is_written_low_half_first()
    {
        var writer = new CanonicalWriter();
        writer.WriteInt128(new Int128(0x0102030405060708, 0x090A0B0C0D0E0F10));
        writer.WriteInt128(-1);
        writer.WriteUInt128(new UInt128(1, 2));

        Assert.Equal(
            Bytes("100F0E0D0C0B0A09 0807060504030201 FFFFFFFFFFFFFFFF FFFFFFFFFFFFFFFF 0200000000000000 0100000000000000"),
            writer.ToArray());
    }

    [Fact]
    public void A_string_is_its_UTF8_byte_count_then_its_bytes()
    {
        var writer = new CanonicalWriter();
        writer.WriteString("Aé");
        writer.WriteString("");

        Assert.Equal(Bytes("03000000 41 C3A9 00000000"), writer.ToArray());
    }

    [Fact]
    public void A_string_with_a_lone_surrogate_is_refused_rather_than_replaced()
    {
        // Replacing it with U+FFFD would make two different strings write the same bytes.
        Assert.Throws<System.Text.EncoderFallbackException>(() => new CanonicalWriter().WriteString("\uD800"));
    }

    [Fact]
    public void An_instant_is_its_seconds_since_the_epoch()
    {
        var writer = new CanonicalWriter();
        writer.WriteInstant(Instant.Epoch.AddSeconds(-1));

        Assert.Equal(Bytes("FFFFFFFFFFFFFFFF"), writer.ToArray());
    }

    [Fact]
    public void A_tagged_value_is_a_presence_byte_its_type_name_and_its_length_prefixed_contents()
    {
        var writer = new CanonicalWriter();
        writer.WriteTagged(new Sample(5));
        writer.WriteTagged(null);

        var name = "Atlasiv.Core.Tests.Replay.CanonicalWriterTests+Sample"u8.ToArray();
        var expected = new CanonicalWriter();
        expected.WriteByte(1);
        expected.WriteUInt32((uint)name.Length);
        var prefix = expected.ToArray();
        Assert.Equal(
            [.. prefix, .. name, .. Bytes("08000000 0500000000000000 00")],
            writer.ToArray());
    }

    [Fact]
    public void A_generic_type_is_refused_because_its_name_would_carry_assembly_versions()
    {
        var writer = new CanonicalWriter();

        Assert.Throws<ArgumentException>(() => writer.WriteTagged(new GenericSample<int>()));
    }

    [Fact]
    public void A_tagged_value_cannot_write_outside_its_own_length()
    {
        var writer = new CanonicalWriter();
        writer.WriteTagged(new Sample(1));
        writer.WriteTagged(new Sample(2));

        // Two values, each self-delimited: changing one changes only its own bytes.
        var other = new CanonicalWriter();
        other.WriteTagged(new Sample(1));
        other.WriteTagged(new Sample(3));
        Assert.Equal(writer.ToArray().Length, other.ToArray().Length);
        Assert.NotEqual(writer.ToArray(), other.ToArray());
    }

    [Fact]
    public void Clear_empties_the_writer_for_reuse()
    {
        var writer = new CanonicalWriter();
        writer.WriteInt64(9);
        writer.Clear();
        writer.WriteByte(7);

        Assert.Equal(Bytes("07"), writer.ToArray());
    }

    // XXH3-128 with seed 0 of the empty input, from the xxHash reference test vectors.
    [Fact]
    public void XxHash128_of_nothing_matches_the_reference_vector() =>
        Assert.Equal(
            UInt128.Parse("99aa06d3014798d86001c324468d497f", System.Globalization.NumberStyles.HexNumber, System.Globalization.CultureInfo.InvariantCulture),
            new CanonicalWriter().XxHash128());

    // FIPS 180-2 test vectors.
    [Fact]
    public void Sha256_matches_the_published_vectors()
    {
        Assert.Equal(
            Bytes("e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"),
            new CanonicalWriter().Sha256());

        var abc = new CanonicalWriter();
        abc.WriteByte((byte)'a');
        abc.WriteByte((byte)'b');
        abc.WriteByte((byte)'c');
        Assert.Equal(Bytes("ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad"), abc.Sha256());
    }

    private static byte[] Bytes(string hex) => Convert.FromHexString(hex.Replace(" ", string.Empty, StringComparison.Ordinal));

    private sealed class Sample(long value) : ICanonicalForm
    {
        public void WriteCanonical(CanonicalWriter writer) => writer.WriteInt64(value);
    }

    private sealed class GenericSample<T> : ICanonicalForm
    {
        public void WriteCanonical(CanonicalWriter writer)
        {
        }
    }
}
