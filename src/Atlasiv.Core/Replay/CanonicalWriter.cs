using System;
using System.Buffers.Binary;
using System.Security.Cryptography;
using System.Text;
using Atlasiv.Core.Time;

namespace Atlasiv.Core.Replay;

/// <summary>
/// Writes the canonical byte form of the authoritative state, the campaign manifest and the input
/// log (spec section 11): fields in a fixed order, integers little-endian at their full width, and
/// no floating point. It also hashes what it has written: XxHash128 for the per-phase state hash,
/// SHA-256 for save integrity.
/// </summary>
/// <remarks>
/// <para>The encoding (ENG-017):</para>
/// <list type="bullet">
/// <item>a byte or Boolean is 1 byte (a Boolean is 0 or 1);</item>
/// <item>a 32-, 64- or 128-bit integer is 4, 8 or 16 bytes, little-endian (a 128-bit integer is its low 64 bits, then its high 64 bits);</item>
/// <item>an <see cref="Instant"/> is its seconds since the epoch, as a signed 64-bit integer;</item>
/// <item>a string is its UTF-8 byte count (unsigned 32-bit), then the bytes;</item>
/// <item>a tagged value (<see cref="WriteTagged"/>) is 0 for null; otherwise 1, the type's full name as a string, the byte count of its contents (unsigned 32-bit), then the contents.</item>
/// </list>
/// <para>
/// A tagged value's type name and length keep two different types, or two values of one type,
/// from ever writing the same bytes. Type names come from the source, so renaming a payload type
/// changes hashes, as any other code change to what is hashed does.
/// </para>
/// <para>Not safe to share between threads.</para>
/// </remarks>
public sealed class CanonicalWriter
{
    // Refuses text UTF-8 cannot hold (a lone surrogate) instead of replacing it, so two strings never write the same bytes.
    private static readonly UTF8Encoding StrictUtf8 = new(encoderShouldEmitUTF8Identifier: false, throwOnInvalidBytes: true);

    private byte[] _bytes = new byte[256];
    private int _length;

    /// <summary>The number of bytes written.</summary>
    public int Length => _length;

    /// <summary>The bytes written so far.</summary>
    public ReadOnlySpan<byte> Written => _bytes.AsSpan(0, _length);

    /// <summary>Writes one byte.</summary>
    public void WriteByte(byte value) => Take(1)[0] = value;

    /// <summary>Writes 1 for true and 0 for false.</summary>
    public void WriteBoolean(bool value) => WriteByte(value ? (byte)1 : (byte)0);

    /// <summary>Writes a signed 32-bit integer, little-endian.</summary>
    public void WriteInt32(int value) => BinaryPrimitives.WriteInt32LittleEndian(Take(4), value);

    /// <summary>Writes an unsigned 32-bit integer, little-endian.</summary>
    public void WriteUInt32(uint value) => BinaryPrimitives.WriteUInt32LittleEndian(Take(4), value);

    /// <summary>Writes a signed 64-bit integer, little-endian.</summary>
    public void WriteInt64(long value) => BinaryPrimitives.WriteInt64LittleEndian(Take(8), value);

    /// <summary>Writes an unsigned 64-bit integer, little-endian.</summary>
    public void WriteUInt64(ulong value) => BinaryPrimitives.WriteUInt64LittleEndian(Take(8), value);

    /// <summary>Writes a signed 128-bit integer, little-endian (low 64 bits first).</summary>
    public void WriteInt128(Int128 value) => BinaryPrimitives.WriteInt128LittleEndian(Take(16), value);

    /// <summary>Writes an unsigned 128-bit integer, little-endian (low 64 bits first).</summary>
    public void WriteUInt128(UInt128 value) => BinaryPrimitives.WriteUInt128LittleEndian(Take(16), value);

    /// <summary>Writes an instant as its seconds since the epoch.</summary>
    public void WriteInstant(Instant value) => WriteInt64(value.SecondsSinceEpoch);

    /// <summary>Writes 0 for null; otherwise 1, then the value.</summary>
    public void WriteOptionalInt64(long? value)
    {
        WriteBoolean(value.HasValue);
        if (value is { } v)
        {
            WriteInt64(v);
        }
    }

    /// <summary>Writes 0 for null; otherwise 1, then the value.</summary>
    public void WriteOptionalInt32(int? value)
    {
        WriteBoolean(value.HasValue);
        if (value is { } v)
        {
            WriteInt32(v);
        }
    }

    /// <summary>Writes 0 for null; otherwise 1, then the instant.</summary>
    public void WriteOptionalInstant(Instant? value) => WriteOptionalInt64(value?.SecondsSinceEpoch);

    /// <summary>Writes a count of the items that follow; never negative.</summary>
    /// <exception cref="ArgumentOutOfRangeException"><paramref name="count"/> is negative.</exception>
    public void WriteCount(int count)
    {
        ArgumentOutOfRangeException.ThrowIfNegative(count);
        WriteUInt32((uint)count);
    }

    /// <summary>Writes a string as its UTF-8 byte count, then the bytes.</summary>
    /// <exception cref="EncoderFallbackException">The string is not valid UTF-16 (it has a lone surrogate).</exception>
    public void WriteString(string value)
    {
        ArgumentNullException.ThrowIfNull(value);
        var count = StrictUtf8.GetByteCount(value);
        WriteUInt32((uint)count);
        StrictUtf8.GetBytes(value, Take(count));
    }

    /// <summary>Writes 0 for null; otherwise 1, then the value's fields (untagged: for a field whose type is fixed).</summary>
    public void WriteOptional(ICanonicalForm? value)
    {
        WriteBoolean(value is not null);
        value?.WriteCanonical(this);
    }

    /// <summary>
    /// Writes a value of an open type (a payload, a command, a hook): 0 for null; otherwise 1, its
    /// type's full name, the byte count of its contents, then its contents.
    /// </summary>
    /// <exception cref="ArgumentException">The value's type is generic: its full name would carry assembly versions.</exception>
    /// <exception cref="InvalidOperationException">The value's contents are over 4 GiB.</exception>
    public void WriteTagged(ICanonicalForm? value)
    {
        if (value is null)
        {
            WriteByte(0);
            return;
        }

        var type = value.GetType();
        if (type.IsGenericType || type.FullName is not { } name)
        {
            throw new ArgumentException(
                "Type " + type + " cannot be hashed: a generic type's full name carries assembly versions.", nameof(value));
        }

        WriteByte(1);
        WriteString(name);
        WriteDelimited(value.WriteCanonical);
    }

    /// <summary>
    /// Writes what <paramref name="write"/> writes, preceded by its byte count (unsigned 32-bit), so
    /// that it can never run into what follows.
    /// </summary>
    /// <exception cref="InvalidOperationException">The contents are over 4 GiB.</exception>
    public void WriteDelimited(Action<CanonicalWriter> write)
    {
        ArgumentNullException.ThrowIfNull(write);
        var lengthAt = _length;
        Take(4);
        write(this);
        var contents = _length - lengthAt - 4;
        BinaryPrimitives.WriteUInt32LittleEndian(_bytes.AsSpan(lengthAt, 4), checked((uint)contents));
    }

    /// <summary>Forgets everything written, keeping the buffer for reuse.</summary>
    public void Clear() => _length = 0;

    /// <summary>A copy of the bytes written.</summary>
    public byte[] ToArray() => Written.ToArray();

    /// <summary>The XxHash128 (XXH3, 128-bit, seed 0) of the bytes written: the per-phase state hash.</summary>
    public UInt128 XxHash128() => System.IO.Hashing.XxHash128.HashToUInt128(Written);

    /// <summary>The SHA-256 of the bytes written, for save integrity.</summary>
    public byte[] Sha256() => SHA256.HashData(Written);

    private Span<byte> Take(int count)
    {
        var needed = checked(_length + count);
        if (needed > _bytes.Length)
        {
            Array.Resize(ref _bytes, int.Max(needed, checked(_bytes.Length * 2)));
        }

        var span = _bytes.AsSpan(_length, count);
        _length = needed;
        return span;
    }
}
