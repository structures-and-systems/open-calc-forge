using System.Text.Json;
using System.Text.Json.Serialization;
using SupportReactions;

string raw;
if (args.Length > 0)
{
    raw = await File.ReadAllTextAsync(args[0]);
}
else
{
    using var reader = new StreamReader(Console.OpenStandardInput());
    raw = await reader.ReadToEndAsync();
}

try
{
    var input = JsonSerializer.Deserialize(raw, AppJsonContext.Default.InputPayload)
        ?? throw new ArgumentException("null input");

    var result = Calculator.Compute(input.Span, input.Loads);

    var output = new SuccessPayload(
        new ResultPayload(result.LeftReaction, result.RightReaction));

    Console.WriteLine(JsonSerializer.Serialize(output, AppJsonContext.Default.SuccessPayload));
    return 0;
}
catch (ArgumentException ex)
{
    Console.WriteLine(JsonSerializer.Serialize(
        new ErrorPayload(ex.Message), AppJsonContext.Default.ErrorPayload));
    return 1;
}
catch (JsonException ex)
{
    Console.WriteLine(JsonSerializer.Serialize(
        new ErrorPayload($"invalid JSON: {ex.Message}"), AppJsonContext.Default.ErrorPayload));
    return 2;
}

// ---- DTOs ----------------------------------------------------------------

record InputPayload(
    [property: JsonPropertyName("span")] double Span,
    [property: JsonPropertyName("loads")] List<Load> Loads);

record ResultPayload(
    [property: JsonPropertyName("left_reaction")] double LeftReaction,
    [property: JsonPropertyName("right_reaction")] double RightReaction);

record SuccessPayload(
    [property: JsonPropertyName("results")] ResultPayload Results)
{
    [JsonPropertyName("status")]
    public string Status => "success";
}

record ErrorPayload(
    [property: JsonPropertyName("message")] string Message)
{
    [JsonPropertyName("status")]
    public string Status => "error";
}

// ---- AOT-safe JSON source generation -------------------------------------

[JsonSerializable(typeof(InputPayload))]
[JsonSerializable(typeof(SuccessPayload))]
[JsonSerializable(typeof(ErrorPayload))]
[JsonSerializable(typeof(List<Load>))]
[JsonSerializable(typeof(UdlLoad))]
[JsonSerializable(typeof(PointLoad))]
[JsonSerializable(typeof(PartialUdlLoad))]
[JsonSerializable(typeof(TriangularLoad))]
internal partial class AppJsonContext : JsonSerializerContext { }
