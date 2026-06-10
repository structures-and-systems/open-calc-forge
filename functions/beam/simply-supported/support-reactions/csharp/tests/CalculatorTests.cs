using SupportReactions;
using Xunit;

namespace SupportReactions.Tests;

public class CalculatorTests
{
    // --- UDL ---

    [Fact]
    public void Udl_Symmetric()
    {
        var result = Calculator.Compute(6.0, [new UdlLoad { W = 10.0 }]);
        Assert.Equal(30.0, result.LeftReaction, precision: 6);
        Assert.Equal(30.0, result.RightReaction, precision: 6);
    }

    [Fact]
    public void Udl_ZeroLoad()
    {
        var result = Calculator.Compute(5.0, [new UdlLoad { W = 0.0 }]);
        Assert.Equal(0.0, result.LeftReaction, precision: 6);
    }

    // --- Point load ---

    [Fact]
    public void PointLoad_AtCentre()
    {
        var result = Calculator.Compute(6.0, [new PointLoad { P = 12.0, A = 3.0 }]);
        Assert.Equal(6.0, result.LeftReaction, precision: 6);
        Assert.Equal(6.0, result.RightReaction, precision: 6);
    }

    [Fact]
    public void PointLoad_Offset()
    {
        // P=12, a=2, span=6 → R_left=8, R_right=4
        var result = Calculator.Compute(6.0, [new PointLoad { P = 12.0, A = 2.0 }]);
        Assert.Equal(8.0, result.LeftReaction, precision: 6);
        Assert.Equal(4.0, result.RightReaction, precision: 6);
    }

    // --- Partial UDL ---

    [Fact]
    public void PartialUdl_HalfSpan()
    {
        // w=10, a=0, b=3, span=6 → R_left=22.5, R_right=7.5
        var result = Calculator.Compute(6.0, [new PartialUdlLoad { W = 10.0, A = 0.0, B = 3.0 }]);
        Assert.Equal(22.5, result.LeftReaction, precision: 6);
        Assert.Equal(7.5, result.RightReaction, precision: 6);
    }

    // --- Triangular ---

    [Fact]
    public void Triangular_LeftToRight()
    {
        // span=6, w_max=12 → R_left=12, R_right=24
        var result = Calculator.Compute(6.0, [new TriangularLoad { WMax = 12.0, Direction = "left-to-right" }]);
        Assert.Equal(12.0, result.LeftReaction, precision: 6);
        Assert.Equal(24.0, result.RightReaction, precision: 6);
    }

    [Fact]
    public void Triangular_RightToLeft()
    {
        var result = Calculator.Compute(6.0, [new TriangularLoad { WMax = 12.0, Direction = "right-to-left" }]);
        Assert.Equal(24.0, result.LeftReaction, precision: 6);
        Assert.Equal(12.0, result.RightReaction, precision: 6);
    }

    // --- Superposition ---

    [Fact]
    public void Superposition_UdlAndPointLoad()
    {
        var result = Calculator.Compute(6.0,
        [
            new UdlLoad { W = 10.0 },
            new PointLoad { P = 12.0, A = 3.0 },
        ]);
        Assert.Equal(36.0, result.LeftReaction, precision: 6);
        Assert.Equal(36.0, result.RightReaction, precision: 6);
    }

    // --- Error cases ---

    [Fact]
    public void ZeroSpan_Throws() =>
        Assert.Throws<ArgumentException>(() => Calculator.Compute(0.0, [new UdlLoad { W = 10.0 }]));

    [Fact]
    public void EmptyLoads_Throws() =>
        Assert.Throws<ArgumentException>(() => Calculator.Compute(6.0, []));

    [Fact]
    public void PointLoad_OutOfRange_Throws() =>
        Assert.Throws<ArgumentException>(() => Calculator.Compute(6.0, [new PointLoad { P = 10.0, A = 7.0 }]));
}
