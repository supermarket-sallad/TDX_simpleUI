class simpleUIMidiMapExt:

	HEADER = ['midi', 'par', 'menuIndex']

	def __init__(self, ownerComp):
		self.ownerComp = ownerComp
		self.tui = ownerComp.parent.tui
		self.midiMappingTable = ownerComp.op('midiMappingTable')
		self.armed = None
		self._outlined = None
		self._clickFrame = -1
		self._ensureHeader()

	def onDestroyTD(self):
		self.OutlineElement(None)

	#---------callbacks
	def OnMidiEvent(self, name, val, prevVal):
		if self.armed is not None:
			armed = self.armed
			self.Disarm()
			if self.tui.par.Midimap.eval():
				parName, menuIndex = armed['par'], armed['menuIndex']
				self.RemoveMappings(parName, menuIndex)
				self.midiMappingTable.appendRow([name, parName, '' if menuIndex is None else menuIndex])
				return

		rising = prevVal <= 0.5 and val > 0.5
		falling = prevVal > 0.5 and val <= 0.5

		self._ensureHeader()
		table = self.midiMappingTable
		for row in range(1, table.numRows):
			if table[row, 'midi'].val != name: continue
			par = getattr(self.tui.par, table[row, 'par'].val, None)
			if par is None or par.readOnly: continue
			menuIndex = table[row, 'menuIndex'].val

			if menuIndex != '':
				if rising:
					par.menuIndex = int(menuIndex)
			elif par.style in ('Float', 'Int', 'RGB'):
				scaled = tdu.remap(val, 0, 1, par.normMin, par.normMax)
				par.val = round(scaled) if par.style == 'Int' else scaled
			elif par.style == 'Toggle' and self.tui.par.Togglewithmidi.eval():
				if rising:
					par.val = not par.eval()
			elif par.style in ('Toggle', 'Momentary'):
				if rising or falling:
					par.val = rising
			elif par.style == 'Pulse':
				if rising:
					par.pulse()

	def OnClick(self, par, menuOption, rightClicked=False, panel=None):
		if not self.tui.par.Midimap.eval(): return
		if par is not None and par.owner != self.tui: return
		tupletPars = self.tui.GetParsFromPanel(panel) if par is None and panel is not None else []

		if rightClicked:
			if par is not None:
				self.RemoveMappings(par.name, menuOption)
			elif tupletPars and not any(c.panel.rselect for c in panel.findChildren(type=PanelCOMP)):
				for p in tupletPars:
					self.RemoveMappings(p.name)
			return

		if tupletPars: return # a tuplet maps per member
		if par is not None:
			if par.readOnly: return
			if par.isMenu and menuOption is None: return # a menu maps per option

		if self._clickFrame == absTime.frame: return
		self._clickFrame = absTime.frame

		clicked = None if par is None else {'par': par.name, 'menuIndex': menuOption if par.isMenu else None}
		self._setArmed(None if clicked == self.armed else clicked)

	#---------mappings
	def GetMidiMappingFromPanel(self, panel, menuOption=None):
		if isinstance(panel, str):
			panel = self.tui.op(panel)
		if panel is None: return ''
		par = self.tui.GetParFromPanel(panel)
		names = [p.name for p in ([par] if par is not None else self.tui.GetParsFromPanel(panel))]
		if not names: return ''

		if par is None or not par.isMenu:
			menuOption = None
		elif menuOption is None:
			element = self.tui.FindElementFromChild(panel)
			while panel is not None and panel != element:
				if panel.name.startswith('option'):
					menuOption = panel.digits
					break
				panel = panel.parent()

		table = self.midiMappingTable
		return ' '.join(table[row, 'midi'].val for row in range(1, table.numRows)
			if table[row, 'par'].val in names
			and (menuOption is None or table[row, 'menuIndex'].val == str(menuOption)))

	def RemoveMappings(self, parName, menuIndex=None):
		self._ensureHeader()
		table = self.midiMappingTable
		for row in range(table.numRows - 1, 0, -1):
			if table[row, 'par'].val == parName and (menuIndex is None or table[row, 'menuIndex'].val == str(menuIndex)):
				table.deleteRow(row)

		if self.armed and self.armed['par'] == parName and (menuIndex is None or self.armed['menuIndex'] == menuIndex):
			self.Disarm()

	def RemoveAllMappings(self):
		choice = ui.messageBox('remove midi mappings', 'this will remove all midi mappings', buttons=['Cancel', 'Remove All'])
		if choice == 0: return
		self.midiMappingTable.clear()
		self._ensureHeader()
		self.Disarm()

	def PruneMappings(self):
		self._ensureHeader()
		table = self.midiMappingTable
		for row in range(table.numRows - 1, 0, -1):
			if getattr(self.tui.par, table[row, 'par'].val, None) is None:
				table.deleteRow(row)
		if self.armed: # the elements may have been rebuilt, so outline the new one
			self._setArmed(self.armed if getattr(self.tui.par, self.armed['par'], None) is not None else None)

	#---------arming
	def Disarm(self):
		self._setArmed(None)

	def OutlineElement(self, element, alpha=0.5):
		if self._outlined is not None and self._outlined.valid:
			self._outlined.par.borderaalpha = 0
		self._outlined = element
		if element is not None:
			element.par.borderaalpha = alpha

	def _setArmed(self, armed):
		self.armed = armed
		panel = None
		par = getattr(self.tui.par, armed['par'], None) if armed else None
		if par is not None:
			panel = next((c for c in self.tui.GetElements() if c.par.Parname.eval() == par.tupletName), None)
		if panel is not None:
			suffix = par.name[len(par.tupletName):]
			if armed['menuIndex'] is not None:
				panel = next(iter(panel.findChildren(name=f"option{armed['menuIndex']}")), None)
			elif suffix:
				panel = next(iter(panel.findChildren(name=f'*_{suffix}', type=PanelCOMP, depth=1)), None)
		self.OutlineElement(panel)

	#---------table
	def _ensureHeader(self):
		table = self.midiMappingTable
		if table.numRows and [c.val for c in table.row(0)[:len(self.HEADER)]] == self.HEADER: return
		if all(c.val == '' for row in table.rows() for c in row):
			table.clear()
		if table.numRows == 0:
			table.appendRow(self.HEADER)
		else:
			table.insertRow(self.HEADER, 0)
