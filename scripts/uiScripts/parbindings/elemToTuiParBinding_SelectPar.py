from typing import Any

def onValueChange(par: Par, prev: Any):
	parent.tui.SyncElement(parent.elem, par)
