import TDFunctions as TDF
import json
from contextlib import contextmanager

class simpleUIExt:
	PAGE_PREFIX = 'PARAMS '
	DEV_PAGE = '(dev)'
	CONFIG_TAG = 'simpleUI_CONFIG'

	KEY_TO_PAR = {
		'page': 'Page',
		'label': 'Label',
		'rangeMin': 'Rangex',
		'rangeMax': 'Rangey',
		'default': 'Default',
		'val': 'Val',
		'menuOptions': 'Menuoptions',
		'select': 'Select',
		'expanded': 'Expanded',
	}

	BUILTIN_TYPES = {

	
		'slider': ('Float', 'Val', ('rangeMin', 'rangeMax', 'default')),
		'slider-vertical': ('Float', 'Val', ('rangeMin', 'rangeMax', 'default')),
		'stepper': ('Int', 'Val', ('rangeMin', 'rangeMax', 'default')),
		'toggle': ('Toggle', 'Val', ('default',)),
		'button': ('Momentary', 'Val', ()),
		'menu': ('Menu', 'Select', ('menuOptions', 'select')),
		'radio-buttons': ('Menu', 'Select', ('menuOptions', 'select')),
		'string': ('Str', 'Val', ('default',)),
		'divider': ('Header', None, ()),
		'chop-viewer': ('CHOP', 'Val', ('rangeMin', 'rangeMax')),
		'meter': ('Float', 'Val', ('rangeMin', 'rangeMax', 'default')),
		'knob': ('Float', 'Val', ('rangeMin', 'rangeMax', 'default')),
		'colorpicker': ('RGB', 'Val', ()),
		'top-viewer': ('TOP', 'Val', ()),
		'perform-monitor': ('Header', None, ()),
		'clock': ('Header', None, ()),
		'clock-digital': ('Header', None, ()),
		'meter-hidden': ('Float', 'Val', ('rangeMin', 'rangeMax', 'default')),
	}

	def __init__(self, ownerComp):
		self.ownerComp = ownerComp
		self.templates = ownerComp.op('TEMPLATE_COMPONENTS')
		self.LayoutStore = ownerComp.op('storedLayout')
	#	self.ColorTable = ownerComp.op('colors/color_table')
		
		TDF.createProperty(self, 'ColorTable', value = ownerComp.op('colors/color_table') , dependable=True, readOnly=False)
		TDF.createProperty(self, 'ParentTui', value = None , dependable=True, readOnly=False)
	
	#------parenting
	def _connectedTui(self):
		connected = self.ownerComp.inputCOMPs
		if len(connected) < 1 or "simpleUI_tui" not in connected[0].tags:
			self.ParentTui = None
			return None
			
		self.ParentTui = connected[0]
		return connected[0]
	
	def onInitTD(self):
		connected = self._connectedTui()
		self.ChangeColorTable()


	def ChangeColorTable(self):		
		connected = self._connectedTui()
		if connected is None or not self.ownerComp.par.Inheritcolor:
			self.ColorTable = self.ownerComp.op('colors/color_table')
			return
		self.ColorTable = connected.ColorTable
		return
			


	#---------element types
	def ElementTypes(self):
		return list(self._templatesByType())

	def TypeSpec(self, typeName):
		template = self._templatesByType().get(typeName)
		if template is None: return None
		style, valuePar, keys = self.BUILTIN_TYPES[typeName]
		return {'style': style, 'valuePar': valuePar, 'keys': keys, 'readOnly': 'readOnlyPar' in template.tags}

	#---------lookup
	def GetElements(self, page: int = None):
		elements = [c for c in self.ownerComp.children
			if c.isCOMP and hasattr(c.par, 'Order') and self._elementType(c) is not None
			and (page is None or self._getPage(c) == page)]
		return sorted(elements, key=lambda c: (self._getPage(c), int(c.par.Order.eval())))

	def FindElementFromChild(self, panel):
		while panel is not None and panel != self.ownerComp:
			if 'tuiElement' in panel.tags: return panel
			panel = panel.parent()
		return None

	def GetParFromPanel(self, panel):
		comp = self.FindElementFromChild(panel)
		if comp is None: return None
		pars = self._elementTuplet(comp)
		if len(pars) < 2: return pars[0] if pars else None

		if pars[0].style == 'RGB' and self.ownerComp.par.Colmode.eval() not in ('rgb', 'rgb255'): return None

		while panel != comp and panel.parent() != comp:
			panel = panel.parent()
		if panel == comp: return None
		return next((p for p in pars if panel.name.endswith('_' + p.name[len(p.tupletName):])), None)

	def GetParsFromPanel(self, panel):
		comp = self.FindElementFromChild(panel)
		return [] if comp is None else self._elementTuplet(comp)

	#---------building
	def CreateLayout(self, layout: list, append: bool = False):
		with self._undoBlock('Create layout' if layout else 'Clear layout'):
			oldElements = [] if append else self.GetElements()
			if not append:
				# a menuSource dies with its element, but the pars are reused to keep their values
				for par in [p for page in self._paramsPages() for p in page.pars if p.style == 'Menu' and p.menuSource]:
					names, labels, val = list(par.menuNames), list(par.menuLabels), par.val
					par.menuSource = ''
					par.menuNames, par.menuLabels = names, labels
					if par.mode == ParMode.CONSTANT and par.val != val:
						par.val = val
				for comp in oldElements:
					comp.destroy()

			takenNames = {p.tupletName for p in self.ownerComp.customPars
				if append or not p.page.name.startswith(self.PAGE_PREFIX)}
			created, parNames = [], []

			for config in layout:
				typeName = config.get('type')
				spec = self.TypeSpec(typeName)
				if spec is None: continue
				style, keys = spec['style'], spec['keys']

				newOp = self.ownerComp.copy(self._templatesByType()[typeName])
				TDF.arrangeNode(newOp, 'bottom')
				newOp.allowCooking = True

				elementVals = {'val': config['default'], **config} if 'default' in config else config
				for key, elemParName in self.KEY_TO_PAR.items():
					elemPar = newOp.par[elemParName]
					if key in elementVals and elemPar is not None:
						elemPar.val = elementVals[key]
				self.ownerComp.ApplySize(newOp)

				pageNum = self._getPage(newOp)
				newOp.par.Order = max((int(c.par.Order.eval()) for c in self.GetElements(pageNum) if c != newOp), default=-1) + 1

				rawName = str(config.get('name') or config.get('label') or typeName)
				baseName = ''.join(ch for ch in rawName if ch.isascii() and ch.isalnum())
				if not baseName[:1].isalpha():
					baseName = 'P' + baseName
				baseName = baseName.capitalize()
				name, i = baseName, 1
				while name in takenNames:
					name = f'{baseName}{i}'
					i += 1
				takenNames.add(name)

				page = self._getParPage(pageNum)
				pars = self._ownerTuplet(name)
				reuse = bool(pars) and pars[0].style == style and pars[0].page.name == page.name
				if not reuse:
					for p in pars:
						if p.valid: p.destroy() # destroying one member can take the whole tuplet with it
					getattr(page, 'append' + style)(name)
					pars = self._ownerTuplet(name)

				par = pars[0]
				par.label = config.get('label', name)
				for p in pars:
					p.readOnly = spec['readOnly']
				if 'rangeMin' in keys and 'rangeMin' in config:
					par.normMin = config['rangeMin']
				if 'rangeMax' in keys and 'rangeMax' in config:
					par.normMax = config['rangeMax']
				if style == 'Menu':
					par.menuSource = f"me.op('{newOp.name}').par.Select"
					if 'select' in config:
						par.default = config['select']
				elif 'default' in config:
					par.default = config['default']

				elemPars = sorted((p for p in newOp.customPars if p.tupletName == spec['valuePar']), key=lambda p: p.vecIndex)
				if not reuse and style != 'Header':
					startVal = config.get('val', config.get('select', config.get('default')))
					if startVal is not None:
						par.val = startVal
					else:
						for elemPar, ownerPar in zip(elemPars, pars):
							ownerPar.default = elemPar.default
							ownerPar.val = elemPar.eval()

				newOp.par.Parname = name
				for elemPar, ownerPar in zip(elemPars, pars):
					elemPar.mode = ParMode.CONSTANT # a template's par can hold an expression
					val = ownerPar.eval()
					if elemPar.eval() != val:
						elemPar.val = '' if val is None else val

				created.append(newOp)
				parNames.append(name)

			if not append:
				for page in self._paramsPages():
					for par in list(page.pars):
						if par.valid and par.tupletName not in parNames:
							par.destroy()
					if not page.pars:
						page.destroy()
						continue
					pageParNames = [p.tupletName for p in page.pars]
					page.sort(*[n for n in parNames if n in pageParNames])
				self.ownerComp.op('midiMap').PruneMappings()

			if created or oldElements:
				self._elementsChanged()
			else:
				self.ownerComp.Relayout()
			return created

	def CreateLayoutFromJSON(self, source, append: bool = False):
		text = source.text if hasattr(source, 'text') else source
		return self.CreateLayout(json.loads(text), append)

	#---------editing
	def ElementEdited(self, comp):
		spec = self.TypeSpec(self._elementType(comp))
		pars = self._elementTuplet(comp)
		if spec is not None and pars:
			par, keys = pars[0], spec['keys']
			if 'rangeMin' in keys:
				par.normMin = comp.par.Rangex.eval()
			if 'rangeMax' in keys:
				par.normMax = comp.par.Rangey.eval()
			if 'default' in keys:
				par.default = comp.par.Default.eval()
			if spec['style'] == 'Menu':
				options = tdu.expand(comp.par.Menuoptions.eval())
				if options and par.default not in options:
					par.default = options[0]

		self._syncParPages()
		self._elementsChanged()

	def MenuOptionsText(self, item):
		if isinstance(item, DAT):
			if not item.isTable: return ''
			options = [item[row, 0].val for row in range(1, item.numRows)]
			return ' '.join(f"'{option}'" if ' ' in option else option for option in options if option)
		par = item[0] if isinstance(item, tuple) else item # a dragged par arrives as a ParGroup, which is a tuple
		return ' '.join(f"'{name}'" for name in getattr(par, 'menuNames', None) or [])

	def ReplaceMenuOptions(self, comp, item):
		optionsText = self.MenuOptionsText(item)
		sourcePar = None if isinstance(item, DAT) else item[0] if isinstance(item, tuple) else item
		canBind = sourcePar is not None and sourcePar.owner != self.ownerComp
		choice = ui.messageBox(
			'Replace menu options',
			f'Replace the options of "{comp.par.Label.eval()}" with:\n{optionsText}',
			buttons=['Cancel', 'Replace', 'Replace and bind'] if canBind else ['Cancel', 'Replace'])
		if choice not in (1, 2): return

		with self._undoBlock('Replace menu options'):
			selected = tdu.expand(optionsText)[0] if sourcePar is None else sourcePar.eval()
			ownerPar = self._elementTuplet(comp)[0]
			comp.par.Menuoptions = optionsText
			comp.par.Select = selected
			ownerPar.val = selected # before binding, so the dropped par keeps its value
			self.ElementEdited(comp)
			if choice == 2:
				sourcePar.bindExpr = f"op('{self.ownerComp.path}').par.{ownerPar.name}"
				sourcePar.mode = ParMode.BIND

	def SyncElement(self, comp, changed):
		if comp.parent() != self.ownerComp: return
		fromElement = changed.owner == comp
		parName = comp.par.Parname.eval()
		valueName = 'Val' if comp.par['Select'] is None else 'Select'

		for suffix in ('',) if comp.par['Valr'] is None else ('r', 'g', 'b'):
			elemPar, ownerPar = comp.par[valueName + suffix], self.ownerComp.par[parName + suffix]
			if ownerPar is None: return
			src, dst = (elemPar, ownerPar) if fromElement else (ownerPar, elemPar)
			val = src.eval()
			if dst.eval() != val:
				dst.val = '' if val is None else val

	#---------removing
	def RemoveComponent(self, comp, confirm: bool = True):
		if comp is None or comp == self.ownerComp.op('HEADER'): return False

		if confirm:
			labelPar = comp.par['Label']
			label = comp.name if labelPar is None else labelPar.eval()
			choice = ui.messageBox(
				'Remove element',
				f'Are you sure you want to delete {self._elementType(comp) or comp.name}: {label}?',
				buttons=['Cancel', 'Delete'])
			if choice != 1: return False

		run('args[0]._destroyComponent(args[1])', self, comp, delayFrames=1)
		return True

	def DestroyPage(self, page: int, confirm: bool = True):
		page = int(page)
		comps = self.GetElements(page)
		if confirm:
			choice = ui.messageBox(
				'Destroy page',
				f'This will delete all {len(comps)} elements on page {page}.\nAre you sure?',
				buttons=['Cancel', 'Destroy Page'])
			if choice != 1: return False

		with self._undoBlock(f'Destroy page {page}'):
			for comp in comps:
				self._destroyElement(comp)
			for comp in self.GetElements():
				if self._getPage(comp) > page:
					comp.par.Page = self._getPage(comp) - 1
			self._syncParPages()
			self._elementsChanged()
			self.ownerComp.par.Numpages -= 1
		return True

	#---------saving and loading
	def StoreLayout(self):
		layout = []
		for comp in self.GetElements():
			typeName = self._elementType(comp)
			config = {
				'page': self._getPage(comp),
				'type': typeName,
				'name': comp.par.Parname.eval(),
				'label': comp.par.Label.eval(),
			}
			for key in self.BUILTIN_TYPES[typeName][2]:
				if key == 'select':
					config[key] = self._elementTuplet(comp)[0].default
				elif comp.par[self.KEY_TO_PAR[key]] is not None:
					config[key] = comp.par[self.KEY_TO_PAR[key]].eval()
			layout.append(config)
		self.LayoutStore.text = json.dumps(layout, indent=1)
		return layout

	def LoadLayout(self, layoutDAT=None):
		w = ui.messageBox(
			"Load Layout",
			"This will overwrite your current layout\nsave first?",
			buttons = ["Cancel", "Save and Load", "Load"]
		)
		if w == 0: return
		if w == 1: self.SaveCurrentLayout()
		
		layoutDAT = layoutDAT or self.LayoutStore
		if not layoutDAT.text.strip(): return []
		return self.CreateLayoutFromJSON(layoutDAT)

	def SaveCurrentLayout(self):
		layoutText = json.dumps(self.StoreLayout(), indent=1)
		ui.clipboard = layoutText

		saveLocation = self.ownerComp.parent()
		newNode = saveLocation.create('textDAT')
		newNode.nodeX = self.ownerComp.nodeX
		newNode.nodeY = self.ownerComp.nodeY - self.ownerComp.nodeHeight / 2 - 30

		nodeName = 'simpleUILayout'
		while saveLocation.op(nodeName) is not None:
			nodeName = TDF.incrementStringDigits(nodeName)
		newNode.name = nodeName
		newNode.text = layoutText
		newNode.par.language = 'json'
		newNode.tags.add(f'{self.CONFIG_TAG}_{self.ownerComp.par.Majorversion.eval()}.{self.ownerComp.par.Minorversion.eval()}')
		return newNode

	def ClearCurrentLayout(self):
		choice = ui.messageBox(
			'Clear config',
			'this will remove everything in the ui.\nYou might want to save your current layout first.',
			buttons=['Cancel', 'Save Before Clearing', 'Clear'])
		if choice == 0: return
		if choice == 1:
			self.SaveCurrentLayout()
		self.CreateLayout([])

	#---------element internals
	def _templatesByType(self):
		return {tag: t for t in self.templates.children if t.isCOMP for tag in t.tags if tag in self.BUILTIN_TYPES}

	def _elementType(self, comp):
		types = self.ElementTypes()
		return next((tag for tag in comp.tags if tag in types), None)

	def _getPage(self, comp):
		return int(comp.par.Page.eval())

	def _elementsChanged(self):
		self.ownerComp.Relayout()
		self.StoreLayout()

	def _destroyElement(self, comp):
		pars = self._elementTuplet(comp)
		for p in pars:
			self.ownerComp.op('midiMap').RemoveMappings(p.name)
		for p in pars: # before the element: a menu par's menuSource points at it
			if p.valid: p.destroy() # destroying one member can take the whole tuplet with it
		comp.destroy()

	def _destroyComponent(self, comp):
		if not comp.valid: return
		with self._undoBlock('Remove element'):
			self._destroyElement(comp)
			for page in self._paramsPages():
				if not page.pars: page.destroy()
			self._elementsChanged()

	@contextmanager
	def _undoBlock(self, name):
		ui.undo.startBlock(name)
		try:
			yield
		finally:
			ui.undo.endBlock()

	#---------par syncing
	def _ownerTuplet(self, name):
		return sorted((p for p in self.ownerComp.customPars if p.tupletName == name), key=lambda p: p.vecIndex)

	def _elementTuplet(self, comp):
		parNamePar = comp.par['Parname']
		return [] if parNamePar is None else self._ownerTuplet(parNamePar.eval())

	def _paramsPages(self):
		return [p for p in self.ownerComp.customPages if p.name.startswith(self.PAGE_PREFIX)]

	def _getParPage(self, pageNum):
		pageName = f'{self.PAGE_PREFIX}{pageNum}'
		if pageName not in [p.name for p in self.ownerComp.customPages]:
			self.ownerComp.appendCustomPage(pageName)
			names = [p.name for p in self.ownerComp.customPages]
			if self.DEV_PAGE in names:
				names.remove(self.DEV_PAGE)
				self.ownerComp.sortCustomPages(*names, self.DEV_PAGE)
		return next(p for p in self.ownerComp.customPages if p.name == pageName)

	def _syncParPages(self):
		parNames = []
		for comp in self.GetElements():
			pars = self._elementTuplet(comp)
			if not pars: continue
			parNames.append(pars[0].tupletName)
			target = self._getParPage(self._getPage(comp))
			for p in pars:
				if p.page.name != target.name: p.page = target # moving one member can move the whole tuplet

		for page in self._paramsPages():
			if not page.pars:
				page.destroy()
				continue
			pageParNames = [p.tupletName for p in page.pars]
			page.sort(*[n for n in parNames if n in pageParNames])
			
	
