from collections import deque


def upper_let(content):  # Μετατρέπει μια λέξη σε κεφαλαία γράμματα
    result = ''  # Αρχικοποιούμε το αποτέλεσμα
    for c in content:
        if c >= 'a' and c <= 'z':
            # Εάν κάποιο γράμμα είναι σε μικρά το μετατρέπει σε κεφαλαίο και το προσθέτει σε αποτέλεσμα
            result += chr(ord(c)-32)
        else:
            result += c  # Αλλιώς βάζει το γράμμα όπως είναι
    return (result)


def read_world():
    filename = input('Give the name of the file that contains the world : ')
    world = []
    valid = ['.', '#', '*']
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            for line in f:  # Διαβάζουμε κάθε γραμμή του περιεχομένου
                ls = []
                # Για κάθε γραμμή χωρίζουμε τα στοιχεία σε μια λίστα
                ls = [x for x in line if x != ' ' and x != '\n']
                for c in ls:
                    if c not in valid:  # Άν υπάρχει λάθος σύμβολο στην υπολίστα επιστρέφει το κενό
                        print('Wrong symbol in the world  : ', c)
                        return
                if ls:
                    world.append(ls)  # Βάζουμε την πάνω υπολίστα στον κόσμο
        if len(world) != 10 or len(world[0]) != 10:
            # Εάν είναι λάθος οι γραμμές η οι στήλες εμφανίζει κατάλληλο μύνημα
            print('Wrong size of rows or cols')
        else:
            for c in world:
                if '*' in c:  # Εάν βρεί αντικέιμενο επιστρέφει τον κόσμο
                    return world
            # Αλλιώς εμφανίζει κατάλληλο μύνημα
            print('There are no objects in the  world ')
    except FileNotFoundError:
        print('File not found ')
        return None


def print_world(world, r, c):
    for i in range(10):
        line = []
        # Αρχικοποιεί μια κενή λίστα 'line' για να αποθηκεύσει τα σύμβολα της τρέχουσας γραμμής προς εκτύπωση.
        for j in range(10):
            # Εάν η τρέχουσα θεση είναι εμπόδιο και η στρατιγική είναι Sweep εμφανίζει H από το Helicopter  αφού παίρνει το ρομπότ και το περνάει πάνω απο τα εμπόδια
            # Εάν η τρέχουσα θέση (i, j) είναι η θέση του ρομπότ (r, c), προσθέτει το 'R' (robot).

            # Διαφορετικά, προσθέτει το σύμβολο του κελιού από τον κόσμο (world[i][j]).
            if (i, j) == (r, c) and world[i][j] == '#':
                line.append('H')
            elif (i, j) == (r, c):
                line.append('R')
            else:
                line.append(world[i][j])

        # Ενώνει τα στοιχεία της λίστας 'line' με κενό (' ')
        print(" ".join(line))
        print()


def in_bounds(r, c):
    # Η συνάρτηση ελέγχει αν το ρομπότ είναι στα όρια του κόσμου
    return 0 <= r < 10 and 0 <= c < 10


def neighbors(world, r, c):
    for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
        nr, nc = r+dr, c+dc
        # έλεχγει αν οι γείτονες είναι μέσα στα όρια και δεν έχουν ωσ στοιχείο εμπόδιο
        if in_bounds(nr, nc) and world[nr][nc] != '#':
            yield nr, nc  # κρατά προσορινά την στήλη και γραμμή του επόμενου γείτονα


def bfs_path(world, startr, startc):  # Βρίσκει την διαδρομή προσ πλησιέστερο αντικείμενο
    temporary = deque()  # αρχικοποιούμε την λίστα
    visited = [(startr, startc)]

    temporary.append((startr, startc, []))
    while len(temporary) > 0:  # όσο η λίστα εχει στοιχέιο
        r, c, path = temporary.popleft()  # Υλοποίηση τησ FIFO
        for nr, nc in neighbors(world, r, c):
            if (nr, nc) not in visited:
                visited = visited+[(nr, nc)]
                newpath = path+[(nr, nc)]
                if world[nr][nc] == '*':
                    return newpath  # Έαν βρεθεί το αντικείμενο ,γυρνάει πίσω η διαδρομή
                temporary.append((nr, nc, newpath))


# Υπολογίζει το επόμενο βήμα του Robot για την υλοποίηση της BFS
def next_step_bfs(world, pos):
    r, c = pos
    # Υπολογίζουμε τη λίστα για το κοντινότερο αντικείμενο
    path = bfs_path(world, r, c)
    return path[0] if len(path) > 0 else pos
    # Εάν υπάρχει αντικείμενο επιστρέφει την πρώτη θέση της διαδρομής αλλιώς επιστρέφει τήν ίδια θέση που ήταν πρίν
# Ορισμός συνάρτησης για τον υπολογισμό του επόμενου βήματος χρησιμοποιώντας τη στρατηγική Sweep.


def next_step_sweep(world, r, c, direction):
    if direction == 1 and c == 9:
        # Έλεγχος: Εάν η κίνηση είναι προς τα δεξιά (direction == 1) ΚΑΙ το ρομπότ είναι στο δεξιό άκρο
        return (r+1 if r+1 <= 9 else r, c, -1)

    if direction == -1 and c == 0:
        # Έλεγχος: Εάν η κίνηση είναι προς τα αριστερά (direction == -1) ΚΑΙ το ρομπότ είναι στο αριστερό άκρο (c == 0).
        return (r+1 if r+1 <= 9 else r, c, 1)

    return (r, c+direction, direction)
    # Επιστρέφει τη νέα κατάσταση


def run(strategy, verbose_every):
    world = read_world()  # Δημιουργείται ο κόσμος εαν το αρχείο είναι valid γία το προγραμμά
    # Αρχικοποίηση βημάτων , συλλεγμένων αντικειμένων και καθορισμός του σημείου έναρξης
    if world == None:
        print('The givven file has an issue ')
        return
    r, c, steps, score = 0, 0, 0, 0
    # Καθορισμός τής πορείας του ρομπότ στη SWEEP (direction = 1 (δεξιά κίνηση) direction = -1 ( αριστερή κίνηση))
    direction = 1
    print('The robot is going to follow the strategy : ', strategy)
    print_world(world, r, c)
    while steps < 80:  # 'ελεγχος συνθήκη τερματισμού
        if world[r][c] == '*':
            score += 1  # Συλλογή αντικειμένου
            print(f"the robot collected a object in row :{r+1} and col:{c+1}")
            world[r][c] = '.'
            if not any('*' in row for row in world):
                print('The movement ends due to no more items in the world ')
                break  # Εάν δέν υπάρχει άλλο αντικείμενο η κίνηση τερματίζει
        else:
            if strategy == 'BFS':
                # Υπολογισμός νέου σημείου πρός το πλησιέστερο αντικείμενο
                r, c = next_step_bfs(world, (r, c))
                steps += 1
            else:
                r, c, direction = next_step_sweep(world, r, c, direction)
                steps += 1
        if verbose_every and steps % verbose_every == 0:  # εμφάνιση του κόσμου & θέση ρομπότ κάθε verbose_every
            print(
                f"Step {steps} | Pos=({r+1},{c+1}) | Score={score} | Strategy={strategy}")
            print_world(world, r, c)
    print('Total steps made by the robot  : ', steps)
    print('Total items the robot collected :', score)
    if steps == 80:
        print('The movement ends because the robot made 80 steps .')
    print_world(world, r, c)


# Επιτρεπτές επιλογές για υλοποίηση προγράμματος
valid_choices = ['BFS', 'SWEEP', 'END']
for choice in valid_choices:
    print(choice)  # Εμφάνιση μενού επιλογών

strategy = input('Choose one of the three options: ')
# Σε περίπτωση που ο χρήστης δώσει την επιλογή σε μικρά το μετατρέπει σε κεφαλαία
strategy = upper_let(strategy)
while strategy not in valid_choices:
    # Εάν ο χρήστης δώσει λάθος επιλογή του ζητάει να ξαναδώσει
    strategy = input('Please enter a valid choice: ')
    strategy = upper_let(strategy)

if strategy == 'END':
    # Ο χρήστης επιλέγει να τερματήσει το πρόγραμμα
    print('You chose to end the program.')
else:
    # Ο χρήστης επιλέγει τη συγχνώτητα που εμφανίζεται ο κόσμος ανάλογα τα βήματα που έχει κάνει το ρομπότ
    answer = input('Give me the frequency of the verbose: ')
    while True:
        try:
            verbose_every = int(answer)
            break
        except ValueError:
            # Ξαναζητάει τη συγχνώτητα εάν δωθεί λάθος
            answer = input('Please enter a valid number for frequency: ')

    run(strategy, verbose_every)
