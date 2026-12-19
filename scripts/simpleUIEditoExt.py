class simpleUIEditoExt:

	MAPPINGS = {
		'Default': 'defaultField',
		'Rangex': 'rangeMinField',
		'Rangey': 'rangeMaxField',
		'Menuoptions': 'menuOptionsField',
		'Order': 'orderField',
		'Page': 'pageField',
	}

	def __init__(self, ownerComp):
		self.ownerComp = ownerComp
		self.EditedElement = ownerComp.par.Selectedcomp.eval() # keeps the outlined element when the extension reloads
		self.tui = ownerComp.parent.tui
		self.focustable = ownerComp.op('focustable')

	#---------editing
	def Open(self):
		self.ownerComp.openViewer()

	def EditElement(self, element):
		if self.EditedElement is not None and self.EditedElement.valid:
			self.EditedElement.par.borderbalpha.val = 0
		self.EditedElement = None
		if element is None or 'tuiElement' not in element.tags: return

		self.EditedElement = element
		element.par.borderbalpha.val = 0.5

		types = self.tui.ElementTypes()
		keys = self.tui.TypeSpec(next(tag for tag in element.tags if tag in types))['keys']
		self.focustable.clear()
		for key in ('default', 'rangeMin', 'rangeMax', 'menuOptions'):
			self.ownerComp.op(f'{key}Header').par.Enable = key in keys
			if key in keys:
				self.focustable.appendRow([f'{key}Field'])
		self.focustable.appendRow(['pageField'])
		self.focustable.appendRow(['orderField'])

		for parName, fieldName in self.MAPPINGS.items():
			if element.par[parName] is not None:
				self.ownerComp.op(fieldName).par.text.val = element.par[parName].eval()

	def EditFromField(self, val, field):
		element = self.EditedElement
		if element is None: return
		parName = next((p for p, fieldName in self.MAPPINGS.items() if fieldName == field.name), None)
		if parName is None or element.par[parName] is None: return
		element.par[parName].val = val
		self.tui.ElementEdited(element)
