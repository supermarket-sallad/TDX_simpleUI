def onOffToOn(panelValue: PanelValue):
	owner, par = panelValue.owner, parent().par
	if owner.name.startswith('option'):
		par.Select.menuIndex = owner.digits
	elif owner.name in ('xpand', 'display'):
		par.Expanded = not par.Expanded.eval()
