#tratando os grafos como dicionario de dicionarios
class Grafo:
    def __init__(self): # inicializa
        self.init = {}

    def add_vertice(self, v):   # se não tiver no array ele adiciona
        if v not in self.init:
            self.init[v] = {}

    def add_aresta(self, u, v, peso=1):   # tu bota 2 vertices que formem um arco.
        self.add_vertice(u)               #ele sempre adiciona os vertices, e a validacao de se o vertice ja existe é na funcao add vertice.
        self.add_vertice(v)
        self.init[u][v] = peso            # coloca peso na matriz.
        self.init[v][u] = peso 

    def n(self):
        return len(self.init)  #procura quantos dicionarios tem
    
    def m(self):
        a = 0
        for viz in self.init.values():   #soma quantos dicionarios tem dentro de cada dicionario.
            a = a + len(viz)
        return a // 2   #como conta duas vezes cada uma divide por 2
    
    def mind(self):                     
        min = None             
        for v in self.init:             #funcao normal de varrer todo o array e botar na variavel o menor valor encontrado
            a = self.d(v)
            if min is None or a < min:
                min = a
        return min
    
    def maxd(self): #funcao normal de varrer todo o array e botar na variavel o maior valor encontrado
        max = None
        for v in self.init:
            a = self.d(v)
            if max is None or a > max:
                max = a
        return max
    
    def viz(self, v):        
        if v in self.init:           
            return list(self.init[v].keys())   # lista os indices dentro do dicionario que é o vertice.
        else:
            return [] 

    def d(self, v):
        if v in self.init:
            return len(self.init[v])     #conta quantas chaves existem dentro do dicionario/vertice
        else:
            return 0
    
    def w(self, u, v):
        if u in self.init and v in self.init[u]: # procura o indice v dentro do dicionario u e retorna o valor de dentro do indice v.
            return self.init[u][v]
        return None

    def bfs(self, s):
        d = {}
        pi = {}
        for v in self.init:      # bota que nenhum vertice foi visitado ainda
            d[v] = 99999999999  #flag de não visitado
            pi[v] = None
        d[s] = 0
        fila = [s]   #cria uma lista com o vertice primeiro
        while len(fila) > 0:   
            u = fila.pop(0)  # tira o elemento inicial      
            for v in self.viz(u):
                if d[v] == 99999999999:  # se tiver flag de nao visitado
                    d[v] = d[u] + 1     # coloca a distancia que ja tem +1
                    pi[v] = u           # e indica o ultimo a ser visitado
                    fila.append(v)      # bota no fim da lista
        return d, pi
    

    def dfs(self, s):  
        pi = {}
        ini = {}
        fim = {}
        marca = {}  
        tempo = [0]  
        for v in self.init:
            marca[v] = 0     #flag de não visitado
            pi[v] = None
            ini[v] = None
            fim[v] = None
        def dfs_visit(u):
            marca[u] = 1            #flag abrindo
            tempo[0] += 1           
            ini[u] = tempo[0]
            for v in self.viz(u):     
                if marca[v] == 0:  #flag de não visitado
                    pi[v] = u
                    dfs_visit(v)
            marca[u] = 2        #flag ja foi aberto totalmente
            tempo[0] += 1
            fim[u] = tempo[0]
        dfs_visit(s)   # chama a funcao
        return pi, ini, fim    
    
    def bf(self, inicio):
        d = {}
        pi = {}
        for v in self.init:
            d[v] = 999999999 #inicializa com uma distancia alta para ser atualizado
            pi[v] = None
        d[inicio] = 0
        arestas = []
        for u in self.init:
            for v in self.init[u]:
                peso = self.init[u][v]
                arestas.append((u, v, peso))
        for i in range(self.n() - 1):  #relaxa as arestas procurando caminhos mais curtos.
            for u, v, peso in arestas:
                if d[u] + peso < d[v]:
                    d[v] = d[u] + peso
                    pi[v] = u
        for u, v, peso in arestas: #caso do ciclo negativo
            if d[u] + peso < d[v]:
                return None, None
        return d, pi   
    
    def djikstra(self, inicio):
        d = {}
        pi = {}
        visitado = {}        
        for v in self.init: #inicializa
            d[v] = 999999999
            pi[v] = None
            visitado[v] = False
        d[inicio] = 0        
        for i in range(self.n()):      #comeca o loop      
            u = None
            for v in self.init:   #escolhe um vertice
                if not visitado[v]:
                    if u is None or d[v] < d[u]:
                        u = v
            if u is None:
                break
            visitado[u] = True    #flag de visitado         
            for v in self.viz(u):               #relaxamento para melhorar as distancias
                peso = self.w(u, v)
                if d[u] + peso < d[v]:
                    d[v] = d[u] + peso
                    pi[v] = u
        return d, pi 

    def coloracao(self):
        vertices = list(self.init.keys())  #pega os vertices
        cores = {v: 0 for v in vertices}
        for v in vertices:
            usadas = set()
            for u in self.viz(v):         #ve as cores dos vizinhos
                if cores[u] != 0:
                    usadas.add(cores[u])
            cor = 1
            while cor in usadas:  #adiciona cor se precisar
                cor += 1
            cores[v] = cor
        k = max(cores.values())
        return cores, k    
    
    def __str__(self):
        a = ""
        for v in self.init:
            a = a + str(v) + ": " + str(self.init[v]) + "\n"
        return a    
    


class Digrafo:
    def __init__(self):  #inicializa
        self.init = {}

    def add_vertice(self, v):     
        if v not in self.init:
            self.init[v] = {}

    def add_aresta(self, u, v, peso=1):
        self.add_vertice(u)
        self.add_vertice(v)
        self.init[u][v] = peso   # adiciona v dentro do dicionario u

    def n(self):
        return len(self.init)     #procura quantos dicionarios tem

    def m(self):
        total = 0
        for saidas in self.init.values():  #conta quantos dicionarios tem dentro de cada dicionario
            total = total + len(saidas)
        return total

    def outneighborhood(self, v):
        if v in self.init:
            return list(self.init[v].keys())   #lista os dicionarios dentro de um determinado dicionario
        return []

    def inneighborhood(self, v):
        a = []
        for u in self.init:         #lista os dicionarios que tem tal dicionario dentro dele
            if v in self.init[u]:
                a.append(u)
        return a

    def indegree(self, v):
        return len(self.inneighborhood(v))   #conta o tamanho da lista

    def outdegree(self, v):
        return len(self.outneighborhood(v))  #conta o tamanho da lista

    def viz(self, v):
        return self.inneighborhood(v) + self.outneighborhood(v)

    def d(self, v):
        return self.indegree(v) + self.outdegree(v)

    def mind(self):
        min = None
        for v in self.init:
            a = self.d(v)  #funcao normal de varrer todo o array e botar na variavel o menor valor encontrado
            if min is None or a < min:
                min = a
        return min

    def w(self, u, v):
        if u in self.init and v in self.init[u]:  # procura o indice v dentro do dicionario u e retorna o valor de dentro do indice v.
            return self.init[u][v]
        return None
        
    def maxd(self):
        max = None
        for v in self.init: #funcao normal de varrer todo o array e botar na variavel o maior valor encontrado
            a = self.d(v)
            if max is None or a > max:
                max = a
        return max
    
    def bfs(self, s):
        d = {}
        pi = {}
        for v in self.init:
            d[v] = 99999999999
            pi[v] = None
        d[s] = 0
        fila = [s]
        while len(fila) > 0:
            u = fila.pop(0) 
            for v in self.outneighborhood(u):
                if d[v] == 99999999999:
                    d[v] = d[u] + 1
                    pi[v] = u
                    fila.append(v)  
        return d, pi

    def dfs(self, s):  
        pi = {}
        ini = {}
        fim = {}
        marca = {}  
        tempo = [0]  
        for v in self.init:
            marca[v] = 0
            pi[v] = None
            ini[v] = None
            fim[v] = None
        def dfs_visit(u):
            marca[u] = 1
            tempo[0] += 1
            ini[u] = tempo[0]
            for v in self.outneighborhood(u):
                if marca[v] == 0:
                    pi[v] = u
                    dfs_visit(v)
            marca[u] = 2
            tempo[0] += 1
            fim[u] = tempo[0]
        dfs_visit(s)
        return pi, ini, fim    

    def bf(self, inicio):
        d = {}
        pi = {}
        for v in self.init:
            d[v] = 999999999
            pi[v] = None
        d[inicio] = 0
        arestas = []
        for u in self.init:
            for v in self.init[u]:
                peso = self.init[u][v]
                arestas.append((u, v, peso))
        for i in range(self.n() - 1):
            for u, v, peso in arestas:
                if d[u] + peso < d[v]:
                    d[v] = d[u] + peso
                    pi[v] = u
        for u, v, peso in arestas:
            if d[u] + peso < d[v]:
                return None, None
        return d, pi
    
    def djikstra(self, inicio):
        d = {}
        pi = {}
        visitado = {}
        for v in self.init:
            d[v] = 999999999
            pi[v] = None
            visitado[v] = False
        d[inicio] = 0
        for i in range(self.n()):
            u = None
            for v in self.init:
                if not visitado[v]:
                    if u is None or d[v] < d[u]:
                        u = v
            if u is None:
                break
            visitado[u] = True
            for v in self.outneighborhood(u):
                peso = self.w(u, v)
                if d[u] + peso < d[v]:
                    d[v] = d[u] + peso
                    pi[v] = u
        return d, pi
    
    def coloracao(self):
        vertices = list(self.init.keys())
        cores = {v: 0 for v in vertices}
        for v in vertices:
            usadas = set()
            for u in self.viz(v): 
                if cores[u] != 0:
                    usadas.add(cores[u])
            cor = 1
            while cor in usadas:
                cor += 1
            cores[v] = cor
        k = max(cores.values())
        return cores, k

    def __str__(self):
        a = ""
        for v in self.init:
            a = a + str(v) + ": " + str(self.init[v]) + "\n"
        return a