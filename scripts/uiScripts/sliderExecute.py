from typing import Any

def onOffToOn(panelValue: PanelValue):
	if panelValue.name == 'rselect':
		parent.elem.par.Val = parent.elem.par.Default.eval()

def onValueChange(panelValue: PanelValue, prev: Any):
	if panelValue.name in ('u', 'v'):
		par = parent.elem.par
		par.Val = round(tdu.remap(tdu.clamp(panelValue.val, 0.0, 1), 0, 1, par.Rangex.eval(), par.Rangey.eval()), 2)
