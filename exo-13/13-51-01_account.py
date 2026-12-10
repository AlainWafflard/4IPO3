class Compte:
	frais = 0.10
	"""
	Exo 13-03-01 : le compte en banque "Renaissance"
	"""
	def __init__(self, owner):
		self.owner = owner
		self.balance = 0

	def __str__(self):
		return "owner : {}; balance : {}".format( self.owner, self.balance)

	def deposer(self, somme):
		self.balance += somme
		self.balance -= self.frais

	def retirer(self, somme):
		if somme > self.balance :
			print('solde insuffisant')
			return
		self.balance -= somme
		self.balance -= self.frais


class CompteCourant(Compte):
	limit = -2500
	frais = 1.00

	def retirer(self, somme):
		if self.balance - somme < self.limit :
			print('solde insuffisant')
			return False
		self.balance -= somme
		self.balance -= self.frais
		return True

	def transferer(self, autre, somme):
		success = self.retirer(somme)
		if success : autre.deposer(somme)


if __name__ == "__main__":
	# MAIN
	kim_cr = Compte("Kim CR")
	kim_cc = CompteCourant("Kim CC")
	jules_cc = CompteCourant("Jules")

	for c in ( kim_cr, kim_cc ):
		c.deposer(1000)
		print(c)
		c.retirer(200)
		print(c)
		c.retirer(1000)
		print(c)
		print()

	kim_cc.transferer(jules_cc, 1000)
	print(c)
	print(jules_cc)
