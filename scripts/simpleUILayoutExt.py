class simpleUILayoutExt:

	COLUMNS = 8

	def __init__(self, ownerComp):
		self.ownerComp = ownerComp

	#---------layout
	def ApplySize(self, comp):
		par = self.ownerComp.par
		hSpacing = par.Horizontalspacing.eval()
		columnStep = (par.Stdwidth.eval() + hSpacing) / self.COLUMNS
		self._setConstant(comp.par.w, round(comp.par.Sizex.eval() * columnStep - hSpacing))
		self._setConstant(comp.par.h, round(comp.par.Sizey.eval() * par.Rowheight.eval()))

	def _setConstant(self, par, val):
		if par.eval() != val: par.val = val

	def Relayout(self):
		# only the current page: the others are laid out when they are switched to
		par = self.ownerComp.par
		hSpacing, vSpacing, rowHeight = par.Horizontalspacing.eval(), par.Verticalspacing.eval(), par.Rowheight.eval()
		
		columnStep = (par.Stdwidth.eval() + hSpacing) / self.COLUMNS
		stacked = par.Stackelements.eval()
		headerHeight = self.ownerComp.op('HEADER').par.h.eval()
		comps = self.ownerComp.GetElements(int(par.Currentpage.eval()))

		rowTop, rowLines, nextCol, taken = headerHeight + vSpacing, 0, 0, set()
	
		for comp in comps:
			self.ApplySize(comp)
			w, h = int(comp.par.Sizex.eval()), int(comp.par.Sizey.eval())
			if stacked:
				cols = range(self.COLUMNS - w + 1)
				slotsInsideRow = [(col, line) for col in cols for line in range(rowLines - h + 1)]
				slotsGrowingRow = [(col, 0) for col in cols]
				slots = slotsInsideRow + slotsGrowingRow
			else:
				slots = [(nextCol, 0)] if nextCol + w <= self.COLUMNS else []

			slot = next(((col, line) for col, line in slots
				if not any((c, l) in taken for c in range(col, col + w) for l in range(line, line + h))), None)
			if slot is None:
				if taken:
					rowTop = rowTop + rowLines * rowHeight + vSpacing
				slot, rowLines, taken = (0, 0), 0, set()

			col, line = slot
			taken.update((c, l) for c in range(col, col + w) for l in range(line, line + h))
			rowLines = max(rowLines, line + h)
			nextCol = col + w

			x = hSpacing + round(col * columnStep)
			y = -(rowTop + line * rowHeight)
			if comp.par.x.eval() != x: comp.par.x = x
			if comp.par.y.eval() != y: comp.par.y = y

		contentBottom = rowTop + rowLines * rowHeight if comps and par.Expanded else headerHeight
		height = contentBottom + vSpacing
		if par.h.eval() != height: par.h.val = height
		
		self.ownerComp.op('focusFinder').par.Find.pulse()
		return height
