import math
import random

from otelo import Otelo


class Node: 

    ITERATIONS = 1000 #número de iteraciones a realizar en la búsqueda a modo de Computational Budget
    CP = 1 / math.sqrt(2)

    def __init__(self, state, parent = None, action = None): #función para incializar un nodo
        self.parent = parent #nodo padre
        self.state = state #estado que representa
        self.action = action # la próxima acción

        self.children = [] #lista de nodos hijos
        self.visits = 0 #número de veces que ha sido visitado
        self.reward = 0 #recompensa total de todas las partidas que pasaron por este estado

        self.untried_actions = state.legal_moves(state.current_player) 


def uct_search(state0):
    root = Node(state0) #creamos el nodo raíz con el estado inicial
    
    for _ in range(Node.ITERATIONS): 
        # vl =  último nodo alcanzado durante la fase de tree policy y que corresponde al estado sl
        vl = tree_policy(root) #selección + expansión
        
        reward = default_policy(vl.state) # simulación

        backup(vl, reward) # propagación

    return best_child(root,0).action

def tree_policy(node):
    while not node.state.is_terminal():
        if node.untried_actions: #si se puede realizar alguna acción que no haya sido ya visitada
            return expand(node)
        else: 
            node = best_child(node, Node.CP)
    return node


def expand(node):
    action = random.choice(node.untried_actions)
    node.untried_actions.remove(action)

    #hacemos una copia del estado del nodo  
    new_state = copied_state(node.state)

    #el estado de este nuevo nodo va a ser el resultado de aplicar la accion seleccionada al nodo padre (al pasado como parámetro)
    # usamos la función de make_move definida en otelo para realizar dicha accion
    new_state.make_move(action[0], action[1], new_state.current_player)

    #añado el hijo resultado de hacer la accion al nodo padre, el que estamos expandiendo 
    child = Node(new_state, parent = node, action = action)

    #una vez creado el nodo hijo, se añade como tal al padre 
    node.children.append(child)

    #se devuelve el nuevo nodo hijo 
    return child

def formule_best_child(child, exploration_parameter):
    part1 = child.reward / child.visits
    part2 = math.sqrt((2*math.log(child.visits)) / child.visits)
    return part1 + exploration_parameter * part2


def best_child(node, exploration_parameter):
    # esta función devuelve literalmente una fórmula tal cual dada en el pseudocódigo

    # lo que hace es que coge todos los hijos que tiene el nodo pasado
    # le hace la fórmula que calcula cual de los hijos tiene la recompensa más grande, 
    # devolviendo entonces la acción que lleva a ese nodo

    # en la documentación (el árticulo referencia 3) dice que si un nodo no tiene visitas 
    # se interprete como se haría mantemáticamente, es decir que se ponga como recompensa infinita
    # de forma que todos los hijos de un nodo se tengan en cuenta al menos una vez

    # también dice que en el caso de que haya empate, se elija al azar 

    # voy a desglosar la fórmula en dos parte para mayor legilibilidad en la fórmula final

    best_reward = float('-Infinity') 
    best_child = []

    for child in node.children: 
        #calculamos la recompensa 
        if (child.visits == 0 ):
            reward = float('+Infinity')

        else: 
            part1 = child.reward / child.visits
            part2 = exploration_parameter * math.sqrt((2*math.log(node.visits)) / child.visits)
            reward = part1 + part2 

        #comparamos y cogemos el máximo 
        if (reward > best_reward ):
            best_reward = reward
            best_child = [child]
        elif (reward == best_reward): #caso de empate 
            best_child.append(child)

    return random.choice(best_child) #devolvemos uno random

def default_policy(state):
    while not state.is_terminal():
        posible_actions = state.legal_moves(state.current_player)
        if (len(posible_actions) == 0): #si no hay acciones posibles por realizar 
            break 

        action = random.choice(posible_actions)
        state.make_move(action[0], action[1], state.current_player)  

    return state.winnerPiecesCount()


def backup(node, reward):
    while node is not None: 
        node.visits += 1
        node.reward += reward
        reward = -reward 

        node = node.parent 

    return


def copied_state(state):
    new_state = Otelo()
    new_state.board = [row[:] for row in state.board]
    new_state.current_player = state.current_player
    return new_state

            