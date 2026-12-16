class Compte:
	__frais = 0.10
	"""
	Exo 13-03-01 : le compte en banque "Renaissance"
	"""
	def __init__(self, owner):
		self._owner = owner
		self._balance = 0

	def __str__(self):
		return "owner : {}; balance : {:8.2f}".format( self._owner, self._balance)

	def deposer(self, somme):
		self._balance += somme
		self._balance -= self.__frais

	def retirer(self, somme):
		if somme > self._balance :
			print('solde insuffisant')
			return
		self._balance -= somme
		self._balance -= self.__frais

	def update(self):
		pass


class CompteCourant(Compte):
	__limit = -2000
	__frais = 1.00
	__frais_negatif = 0.005		# 0.5% frais journalier si solde négatif
	__cadeau = 50

	def __init__(self, owner):
		super().__init__(owner)
		self.deposer(self.__cadeau)

	def retirer(self, somme):
		if self._balance - somme < self.__limit :
			print('solde insuffisant')
			return False
		self._balance -= somme
		self._balance -= self.__frais
		return True

	def transferer(self, autre, somme):
		success = self.retirer(somme)
		if success : autre.deposer(somme)

	def update(self):
		# ponctionner le compte si négatif
		if self._balance < 0 :
			self._balance += self.__frais_negatif * self._balance	# "+=" car solde négatif


class CompteEpargne(Compte):
	taux = 0.001

	def deposer(self, somme):
		self._balance += somme

	def retirer(self, somme):
		if somme > self._balance :
			print('solde insuffisant')
			return
		self._balance -= somme

	def update(self):
		self._balance *= 1 + self.taux


if __name__ == "__main__":
	# MAIN
	kim_cr = Compte("Kim CR")
	kim_cc = CompteCourant("Kim CC")
	kim_ce = CompteEpargne("Kim CE")
	jules_cc = CompteCourant("Jules")
	day_nb = 0

	for c in ( kim_cr, kim_cc, kim_ce ):
		c.deposer(1000)
		print(day_nb, c)
		c.update()
	day_nb += 1

	for c in (kim_cr, kim_cc, kim_ce):
		c.retirer(200)
		print(day_nb, c)
		c.retirer(1000)
		print(day_nb, c)
		c.update()

	for _ in range(30):
		for c in (kim_cr, kim_cc, kim_ce):
			c.update()
		day_nb += 1
	print(day_nb, kim_cr)
	print(day_nb, kim_cc)
	print(day_nb, kim_ce)
	day_nb += 1

	kim_cc.transferer(jules_cc, 1000)
	kim_cc.transferer(jules_cc, 1000)
	for c in (kim_cr, kim_cc, kim_ce):
		c.update()
	print(day_nb, kim_cr)
	print(day_nb, kim_cc)
	print(day_nb, kim_ce)
	print(day_nb, jules_cc)
	day_nb += 1

