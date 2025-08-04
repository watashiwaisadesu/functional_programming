import dis

a = 6
dis.dis(lambda: 'a < 5' if a < 5 else 'a >= 5')