# Lets CACE's batch CLI run without Tk: replaces matplotlib's TkAgg backend module by a stub (no GUI is used).
import sys, types
m = types.ModuleType("matplotlib.backends.backend_tkagg")
class FigureCanvasTkAgg:
    def __init__(self, *a, **k): raise RuntimeError("Tk GUI not available")
class NavigationToolbar2Tk(FigureCanvasTkAgg): pass
m.FigureCanvasTkAgg = FigureCanvasTkAgg
m.NavigationToolbar2Tk = NavigationToolbar2Tk
sys.modules["matplotlib.backends.backend_tkagg"] = m
