import TDFunctions as TDF
import colorsys
import math

class colorpickerExt:

	def __init__(self, ownerComp):
		self.ownerComp = ownerComp
		self.temporaryRGB = (0, 0, 0)

		for name, value in {
			'SelectedU': -1.0,
			'SelectedV': -1.0,
			'HoveredU': -1.0,
			'HoveredV': -1.0,
			'ValueSlider': 1,
			'TempR': ownerComp.par.Valr,
			'TempG': ownerComp.par.Valg,
			'TempB': ownerComp.par.Valb,
		}.items():
			TDF.createProperty(self, name, value=value, dependable=True, readOnly=False)

		self.SyncFromVal(force=True)

	#---------color wheel
	def SyncFromVal(self, force=False):
		rgb = self._currentVal()
		if not force and all(abs(a - b) < 1e-4 for a, b in zip(rgb, self.temporaryRGB)): return

		hue, saturation, value = colorsys.rgb_to_hsv(*rgb)
		self.ValueSlider = value
		if value > 0:
			angle = (hue - 0.5) * math.pi * 2
			self.SelectedU = 0.5 + math.cos(angle) * saturation * 0.5
			self.SelectedV = 0.5 + math.sin(angle) * saturation * 0.5
		elif self.SelectedU < 0:
			self.SelectedU, self.SelectedV = 0.5, 0.5
		self.OnChange()

	def OnChange(self):
		dx, dy = self.SelectedU - 0.5, self.SelectedV - 0.5
		radius = math.hypot(dx, dy)
		if radius > 0.5:
			dx, dy, radius = dx * 0.5 / radius, dy * 0.5 / radius, 0.5
		self.SelectedU, self.SelectedV = 0.5 + dx, 0.5 + dy

		hue = math.atan2(dy, dx) / (math.pi * 2) + 0.5
		self.TempR, self.TempG, self.TempB = colorsys.hsv_to_rgb(hue, radius * 2, 1)
		self.temporaryRGB = colorsys.hsv_to_rgb(hue, radius * 2, self.ValueSlider)

	def ApplyColors(self):
		self.ownerComp.parGroup.Val = self.temporaryRGB

	#---------color fields
	def UpdateFields(self, parGroup, textFieldOPs):
		self._fieldPars = textFieldOPs
		try:
			rgb = tuple(float(x) for x in parGroup.eval())
		except Exception:
			rgb = self._currentVal()

		mode = str(parent.tui.par.Colmode.eval()).lower()
		if mode == 'hex':
			texts = ['#' + ''.join(f'{max(0, min(255, round(x * 255))):02X}' for x in rgb), '', '']
		elif mode == 'rgb255':
			texts = [round(x * 255) for x in rgb]
		elif mode == 'hsv':
			hue, saturation, value = colorsys.rgb_to_hsv(*rgb)
			texts = [hue * 360, round(saturation, 2), round(value, 2)]
		else:
			texts = [round(x, 2) for x in rgb]

		for par, text in zip(textFieldOPs, texts):
			if par.eval() != text:
				par.val = text

	def SetFromFields(self, fields):
		mode = str(parent.tui.par.Colmode.eval()).lower()
		try:
			if mode == 'hex':
				digits = str(fields if isinstance(fields, str) else fields[0]).strip().lstrip('#').lower().removeprefix('0x')
				if len(digits) in (3, 4):
					digits = ''.join(ch * 2 for ch in digits)
				if len(digits) not in (6, 8):
					raise ValueError('bad hex')
				rgb = tuple(int(digits[i:i + 2], 16) / 255 for i in (0, 2, 4))
			else:
				rgb = tuple(float(str(x).strip()) for x in fields)
				if mode == 'rgb255':
					rgb = tuple(x / 255 for x in rgb)
				elif mode == 'hsv':
					hue, saturation, value = rgb
					rgb = colorsys.hsv_to_rgb((hue % 360) / 360, max(0.0, min(1.0, saturation)), max(0.0, value))
		except (ValueError, TypeError, IndexError):
			if getattr(self, '_fieldPars', None):
				self.UpdateFields(self.ownerComp.parGroup.Val, self._fieldPars)
			return

		if all(abs(a - b) < 1e-5 for a, b in zip(rgb, self._currentVal())): return

		self.ownerComp.parGroup.Val = rgb
		self.SyncFromVal(force=True)

	#---------reading colors
	def _currentVal(self):
		return tuple(p.eval() for p in self.ownerComp.parGroup.Val)
