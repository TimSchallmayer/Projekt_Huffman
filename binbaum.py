class Knoten:
    def __init__(self, inhalt, haufigkeit):
        self.inhalt = inhalt
        self.rechts = None
        self.links = None
        self.haufigkeit = haufigkeit
        self.oben = None
        
    def ist_blatt(self):
        if self.links or self.rechts:
            return False
        return True  
    def tiefe_knoten(self):
        return max(self.hilfe_tief(self.links), self.hilfe_tief(self.rechts))

    def hilfe_tief(self, k):
        if k == None:
            return 0
        return 1 + max(self.hilfe_tief(k.links), self.hilfe_tief(k.rechts))

class Binbaum:
    """
    Binaerbaum
    """
    def __init__(self):
        self.baum = None

    def istleer(self):
        return self.baum is None

    def einfuegen(self,el):
        self.baum= self._einf(self.baum,el)
        
    def _einf(self, baum, el):
        if not baum:             return Knoten(el)
        elif baum.inhalt == el:  return baum
        elif baum.inhalt < el:   baum.rechts = self._einf(baum.rechts,el)
        else:                    baum.links  = self._einf(baum.links,el)
        return baum
    
    def hoehe(self):
        return self._hoehe(self.baum)
    def _hoehe(self, baum):
        if not baum:
            return 0
        return 1 + max(self._hoehe(baum.links), self._hoehe(baum.rechts))
    
    def ordnen(self):
        pass
    def traversierung_baum(self): 
        res = ""
        for i in range(self.hoehe()):
            kinder = self.get_kinder(1, i + 1, self.baum)
            if not kinder:
                continue

            res += f"{i}{kinder}"
        return res
    
    def get_kinder(self, tiefe, soll, baum):  
        if not baum:
            return ""     
        if tiefe == soll and baum.ist_blatt():
            return baum.inhalt
        return f"{self.get_kinder(tiefe+1, soll, baum.links)}" + f"{self.get_kinder(tiefe+1, soll, baum.rechts)}"

    
    def show (self):
        if self.baum :            
            self._showtree (self.baum, 0)
        else         : print("-Leer")

    def _showtree (self, baum, h):
        if baum:
           self._showtree (baum.rechts,h+1)
           for _ in range (h) : print("\t", end=' ')
           print(f"{baum.inhalt} --<")
           self._showtree (baum.links,h+1)
        else :
           for _ in range (h) : print("\t", end=' ')
           print("-Leer")

