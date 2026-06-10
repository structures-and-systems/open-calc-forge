using System.Text.Json;
using System.Text.Json.Serialization;

namespace SupportReactions;

[JsonPolymorphic(TypeDiscriminatorPropertyName = "type")]
[JsonDerivedType(typeof(UdlLoad), "udl")]
[JsonDerivedType(typeof(PointLoad), "point_load")]
[JsonDerivedType(typeof(PartialUdlLoad), "partial_udl")]
[JsonDerivedType(typeof(TriangularLoad), "triangular")]
public abstract class Load { }

public class UdlLoad : Load
{
    [JsonPropertyName("w")] public double W { get; set; }
}

public class PointLoad : Load
{
    [JsonPropertyName("P")] public double P { get; set; }
    [JsonPropertyName("a")] public double A { get; set; }
}

public class PartialUdlLoad : Load
{
    [JsonPropertyName("w")] public double W { get; set; }
    [JsonPropertyName("a")] public double A { get; set; }
    [JsonPropertyName("b")] public double B { get; set; }
}

public class TriangularLoad : Load
{
    [JsonPropertyName("w_max")] public double WMax { get; set; }
    [JsonPropertyName("direction")] public string Direction { get; set; } = "";
}
