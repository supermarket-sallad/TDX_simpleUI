def onValueChange(comp: textCOMP, value: str, prevValue: str):
	op('parNameField').par.text = ' '.join(parent.builder.CreateValidParName(name) for name in tdu.expand(value))
