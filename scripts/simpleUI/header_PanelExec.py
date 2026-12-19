from typing import Any

def onValueChange(panelValue: PanelValue, prev: Any):
	if not parent.tui.par.Editmode.eval(): return
	if panelValue.name == 'click' and panelValue.val < 2: return
	op('builder').Open()
