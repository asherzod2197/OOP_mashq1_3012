class Chiroq:
    def __init__(self):
        self.holat = False

    def yoqish(self):
        self.holat = True
        print("💡 Chiroq yoqildi")

    def ochirish(self):
        self.holat = False
        print("🌑 Chiroq o‘chirildi")


chiroq = Chiroq()
chiroq.yoqish()
chiroq.ochirish()
