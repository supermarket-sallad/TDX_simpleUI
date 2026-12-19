from typing import Any

def onValueChange(panelValue: PanelValue, prev: Any):
	elem, source = parent.elem, panelValue.owner.name
	if source == 'colorwheel':
		if panelValue.name == 'u':
			elem.SelectedU = panelValue.val
			elem.OnChange()
		elif panelValue.name == 'v':
			elem.SelectedV = panelValue.val
			elem.OnChange()
		elif panelValue.name == 'insideu':
			elem.HoveredU = panelValue.val
		elif panelValue.name == 'insidev':
			elem.HoveredV = panelValue.val
	elif source == 'valueslider' and panelValue.name == 'v':
		elem.ValueSlider = tdu.clamp(panelValue.val, 0.0, 1.0)
		elem.OnChange()
	elif source == 'colorpicker' and panelValue.name == 'focusselect' and not panelValue.val:
		elem.ApplyColors()
