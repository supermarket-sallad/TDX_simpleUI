from typing import Any

def onValueChange(par: Par, prev: Any):
	if par.tupletName == 'Val':
		parent.elem.SyncFromVal()
