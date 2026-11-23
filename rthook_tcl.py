import os, sys
base = getattr(sys, "_MEIPASS", os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault("TCL_LIBRARY", os.path.join(base, "tcl9.0"))
os.environ.setdefault("TK_LIBRARY", os.path.join(base, "tk9.0"))