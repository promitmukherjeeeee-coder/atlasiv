namespace Atlasiv.Core.Replay;

/// <summary>
/// Something that is part of the authoritative state, an order or an event, and so must have one
/// canonical byte form for the state hash and the input log (spec section 11).
/// </summary>
/// <remarks>
/// An implementation writes its fields in a fixed order with the <see cref="CanonicalWriter"/>'s
/// methods: integers, instants and strings, never floating point (hard rule 2). Collections go in
/// ascending stable-ID order or in their own defined order, never in hash-container order (hard
/// rule 5). Any change to what it writes changes replay hashes, so it is a deliberate change.
/// </remarks>
public interface ICanonicalForm
{
    /// <summary>Writes this value's fields, in their fixed order.</summary>
    void WriteCanonical(CanonicalWriter writer);
}
