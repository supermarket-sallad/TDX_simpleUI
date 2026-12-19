class KnobExt:

	def __init__(self, ownerComp):
		self.ownerComp = ownerComp
		self.val = tdu.remap(ownerComp.par.Val, ownerComp.par.Rangex, ownerComp.par.Rangey, 0, 1)
		self.Sensitivity = ownerComp.parent.tui.par.Knobsensitivity.eval()
		self.Pickup = False

	def UpdateKnob(self, value, prev):
		if not self.Pickup:
			self.Pickup = True
			return

		self.val = tdu.clamp(self.val + (value - prev) * self.Sensitivity, 0.0, 1.0)
		self.ownerComp.par.Val = round(tdu.remap(self.val, 0, 1, self.ownerComp.par.Rangex, self.ownerComp.par.Rangey), 2)
