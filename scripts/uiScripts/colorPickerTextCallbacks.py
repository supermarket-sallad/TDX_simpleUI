def onValueChange(comp: textCOMP, value: str, prevValue: str):
	comp.parent.elem.SetFromFields([op(f'numDisplay_{channel}').par.text.eval() for channel in 'rgb'])
