from typing import Any

def onOffToOn(panelValue: PanelValue):
	if panelValue.name == 'rselect':
		parent.tui.RemoveComponent(parent.tui.FindElementFromChild(panelValue.owner))

def onValueChange(panelValue: PanelValue, prev: Any):
	if panelValue.name == 'click' and panelValue.val >= 2:
		element = parent.tui.FindElementFromChild(panelValue.owner)
		if element is None: return
		parent.tui.op('editor').par.Selectedcomp.val = element
		parent.tui.op('editor').Open()
