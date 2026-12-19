from typing import Any

def onValueChange(par: Par, prev: Any):
	if par.name == 'Expanded':
		parent.tui.Relayout()
