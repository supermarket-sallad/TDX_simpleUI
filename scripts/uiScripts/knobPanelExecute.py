from typing import Any

def onValueChange(panelValue: PanelValue, prev: Any):
	if panelValue.name == 'v':
		parent.elem.UpdateKnob(panelValue.val, prev)
	elif panelValue.name == 'select':
		parent.elem.Pickup = False
	elif panelValue.name == 'rselect':
		parent.elem.par.Val.val = parent.elem.par.Default.eval()
		parent.elem.Pickup = False
