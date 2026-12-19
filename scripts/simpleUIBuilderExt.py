import re

class simpleUIBuilderExt:

	FIELD_PRESETS = {
		'string': {'defaultField': ('string', 'hello!')},
		'stepper': {'defaultField': ('integer', '0'), 'rangeMinField': ('integer', '0'), 'rangeMaxField': ('integer', '12')},
		'menu': {'menuOptionsField': (None, 'option1 option[2-3]')},
		'radio-buttons': {'menuOptionsField': (None, 'option1 option[2-3]')},
		'chop-viewer': {'defaultField': ('string', '')},
	}
	FLOAT_PRESET = {'defaultField': ('float', '0.5'), 'rangeMinField': ('float', '0'), 'rangeMaxField': ('float', '1')}

	def __init__(self, ownerComp):
		self.ownerComp = ownerComp
		self.simpleUI = ownerComp.parent.tui
		self.rangeOPs = (op('rangeminHeader'), op('rangeMinField'), op('rangemaxHeader'), op('rangeMaxField'))
		self.defaultOPs = (op('defaultHeader'), op('defaultField'))
		self.menuOptionsOPs = (op('menuOptionsHeader'), op('menuOptionsField'))
		self.focustable = ownerComp.op('focustable')

	#---------building
	def Open(self):
		self.ownerComp.openViewer(unique=False)
		self.ownerComp.op('typeField').par.text = ''

	def Append(self):
		created = self.simpleUI.CreateLayout(self.GatherConfigs(), append=True)
		if created:
			self.ownerComp.op('appendTrigger').par.trigger.pulse()
		return created

	def GatherConfigs(self):
		base = self.GatherConfig()
		if base is None: return []
		labels = tdu.expand(self._field('labelField'))
		names = tdu.expand(self._field('parNameField'))
		if not labels:
			labels = names or [base['type'].capitalize()]
		if len(names) != len(labels):
			names = [self.CreateValidParName(label) for label in labels]
		return [{**base, 'label': label, 'name': name} for label, name in zip(labels, names)]

	def GatherConfig(self):
		uiType = self._field('typeField').lower()
		spec = self.simpleUI.TypeSpec(uiType)
		if spec is None: return None
		keys, style = spec['keys'], spec['style']
		toNumber = (lambda text: round(float(text))) if style == 'Int' else float

		config = {'page': int(self.simpleUI.par.Currentpage.eval()), 'type': uiType}

		for key in ('rangeMin', 'rangeMax'):
			text = self._field(key + 'Field') if key in keys else ''
			if text:
				config[key] = toNumber(text)
		if 'rangeMin' in config and 'rangeMax' in config:
			config['rangeMin'], config['rangeMax'] = sorted((config['rangeMin'], config['rangeMax']))

		if 'default' in keys:
			text = self._field('defaultField')
			if style == 'Str':
				config['default'] = text
			elif style == 'Toggle':
				config['default'] = False
			elif text:
				num = toNumber(text)
				config['default'] = max(config.get('rangeMin', num), min(config.get('rangeMax', num), num))

		if style == 'Menu':
			config['menuOptions'] = self._field('menuOptionsField') or 'option1 option[2-3]'
			config['select'] = tdu.expand(config['menuOptions'])[0]

		return config

	#---------fields
	def SetDefaultsFromType(self, typeName):
		hasRange = typeName in ('slider', 'slider-vertical', 'meter', 'stepper', 'knob', 'chop-viewer')
		for field in self.rangeOPs: field.par.Enabled.val = hasRange
		for field in self.defaultOPs: field.par.Enabled.val = hasRange or typeName == 'string'
		for field in self.menuOptionsOPs: field.par.Enabled.val = typeName in ('menu', 'radio-buttons')

		self.focustable.clear()
		for fieldName in ('typeField', 'labelField', 'parNameField'):
			self.focustable.appendRow([fieldName])
		for fieldName in ('rangeMinField', 'rangeMaxField', 'defaultField', 'menuOptionsField'):
			if self.ownerComp.op(fieldName).par.Enabled.eval():
				self.focustable.appendRow([fieldName])

		if typeName not in self.simpleUI.ElementTypes(): return
		for fieldName, (fieldType, text) in self.FIELD_PRESETS.get(typeName, self.FLOAT_PRESET).items():
			field = self.ownerComp.op(fieldName)
			if fieldType:
				field.par.type = fieldType
			field.par.text = text
		self.ownerComp.op('labelField').par.text = typeName.split('-')[0]

	def CreateValidParName(self, name: str, fallback: str = 'Par') -> str:
		cleaned = re.sub(r'[^A-Za-z0-9]+', '', str(name)).capitalize()
		if not cleaned or cleaned[0].isdigit():
			cleaned = f'{fallback}{cleaned}'
		return cleaned

	#---------reading fields
	def _field(self, name):
		return str(self.ownerComp.op(name).par.text.eval()).strip()
