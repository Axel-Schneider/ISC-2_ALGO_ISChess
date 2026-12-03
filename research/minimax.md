# Minimax aglo

## Sources

- tictactoe

https://www.youtube.com/watch?v=5y2a0Zhgq0U

- Chess minimax + alpha-beta

https://www.youtube.com/watch?v=-ivz8yJ4l4E

- Negamax 

https://www.youtube.com/watch?v=6ib1Kf44KR0

- alpha-beta

https://www.youtube.com/watch?v=j_ZHeE87udo

## Explication

### Minimax

De ce que je comprend de l'algo minimax, on evalue les situations enfants et la valeur de notre situation est la meilleurs enfant si on joue et la pire si l'adversaire joue

![minimax schema](./minimax_chess.png)

### Alpha-beta pruning

Alpja-beta pruning permet de ne pas aller voir des branche dont on sait que le resultat import peu. Par exemple, si on cherche le minimum et que la situation enfant on peut dire qu'elle sera dans tout les cas superieur au minimum d'un autre enfant. 

![alpha-beta schema](./alpha-beta_pruning.png)

### Negamax 

Negamax, est une methode pour simplifier l'ecriture de minimax. 

Minimax utilise deux méthode de calcul : *min* et *max*

Negamax combine les deux methode avec un moins pour inversé les scores.