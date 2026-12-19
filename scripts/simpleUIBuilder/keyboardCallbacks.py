def onKey(dat: keyboardinDAT, keyInfo: KeyboardInDATInfo):
	if keyInfo.key == 'enter' and keyInfo.state:
		parent.builder.Append()
