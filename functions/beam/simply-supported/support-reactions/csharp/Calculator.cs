namespace SupportReactions;

public static class Calculator
{
    public record Result(double LeftReaction, double RightReaction);

    public static Result Compute(double span, IEnumerable<Load> loads)
    {
        if (span <= 0)
            throw new ArgumentException("span must be greater than 0", nameof(span));

        var loadList = loads.ToList();
        if (loadList.Count == 0)
            throw new ArgumentException("loads must not be empty", nameof(loads));

        double left = 0, right = 0;
        foreach (var load in loadList)
        {
            var (l, r) = load switch
            {
                UdlLoad u => ReactionsUdl(span, u.W),
                PointLoad p => ReactionsPointLoad(span, p.P, p.A),
                PartialUdlLoad pu => ReactionsPartialUdl(span, pu.W, pu.A, pu.B),
                TriangularLoad t => ReactionsTriangular(span, t.WMax, t.Direction),
                _ => throw new ArgumentException($"unknown load type: {load.GetType().Name}")
            };
            left += l;
            right += r;
        }
        return new Result(left, right);
    }

    private static (double, double) ReactionsUdl(double span, double w)
    {
        var r = w * span / 2.0;
        return (r, r);
    }

    private static (double, double) ReactionsPointLoad(double span, double P, double a)
    {
        if (a < 0 || a > span)
            throw new ArgumentException("point_load 'a' must be within [0, span]");
        return (P * (span - a) / span, P * a / span);
    }

    private static (double, double) ReactionsPartialUdl(double span, double w, double a, double b)
    {
        if (a < 0 || b > span || a >= b)
            throw new ArgumentException("partial_udl requires 0 <= a < b <= span");
        var length = b - a;
        var total = w * length;
        var centroid = a + length / 2.0;
        var rRight = total * centroid / span;
        return (total - rRight, rRight);
    }

    private static (double, double) ReactionsTriangular(double span, double wMax, string direction)
    {
        var total = 0.5 * wMax * span;
        return direction switch
        {
            "left-to-right" => (total / 3.0, total * 2.0 / 3.0),
            "right-to-left" => (total * 2.0 / 3.0, total / 3.0),
            _ => throw new ArgumentException($"triangular 'direction' must be 'left-to-right' or 'right-to-left'")
        };
    }
}
