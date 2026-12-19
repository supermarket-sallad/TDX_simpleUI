from typing import Any

def onValueChange(panelValue: PanelValue, prev: Any):
	if panelValue.name == 'lselect':
		parent().par.Val = panelValue.val
