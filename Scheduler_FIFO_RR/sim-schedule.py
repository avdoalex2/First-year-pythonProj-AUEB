from collections import deque


def separation(content):  # Συνάρτηση για τον διαχωρισμό των λέξεων σε λίστα
    cur_word = ''  # Αρχικοποίηση κάθε λέξης του content
    # Έαν το πρώτο γράμμα του περιεχομένου είναι ένα απο αυτά τα σύμβολα τότε δεν αποθηκεύουμε κατι απο αυτό το περιεχόμενο
    if content[0] == '#' or content[0] == ' ' or content[0] == '\n':
        return False
    procs = []
    for c in content:
        if c == ' ' or c == '\n':  # Εάν βρεθεί ένα απο αυτά τα σύμβολα μέσα το περιεχόμενο βάζει την λέξη στη λίστα
            if cur_word != '':
                procs.append(cur_word)
                cur_word = ''
        else:
            cur_word += c  # Αλλιώς προσθέτει το γράμμα
    if cur_word != '':
        procs.append(cur_word)
    return procs  # Επιστροφή της λίστας


def read_processes():  # Διάβασμα του αρχείου
    filename = input('Give me the name of file that contains the processes : ')
    procs = []
    try:
        with open(filename, mode='r', encoding='Utf-8') as content:
            for line in content:  # Γιά κάθε γραμμή του περιεχομένου

                temp = []
                # Δημιουργείται ειτε λίστα 2 στοιχείων(όνομα διεργασίας, χρόνος εκτέλεσης)
                temp = separation(line)
                if temp == False:
                    continue  # εάν δεν υπάρχει διεργασία στη γραμμή ,πάμε στην επόμενη
                if temp:  # Εάν η λίστα περιέχει στοιχεία
                    # Προσθέτουμε ταπλε (όνομα διεργασιας ,χρόνος εκτέλεσης )
                    procs = procs + [(temp[0], float(temp[1]))]

        return procs
    except FileNotFoundError:
        print('File not found ')
        return None


def simulate_fcfs(procs):  # Συνάρτηση First Come First Serve
    schedule = []
    avg_time = 0
    total_time = 0
    wait_time = []  # λίστα με τους χρόνους αναμονής κάθε διεργασίας
    for (np, tp) in procs:  # Γιά κάθε ταπλε του procs
        schedule = schedule + [np, int(tp)]
        # Αρχικοποιούμε όλες τις διεργασίες με 0 χρόνο αναμονής
        wait_time += [np, 0]
    for i in range(1, len(schedule), 2):
        # προσθέτουμε όλους τούς χρόνους εκτέλεσης γιά τον συνολικό χρόνο αναμονής
        total_time = total_time + schedule[i]
    for i in range(len(schedule)-1, 1, -2):
        sum = 0
        # Προσθέτουμε,από την τελευταία προσ τήν αρχική διεργασία , τούς χρόνους εκτέλεσης των προηγούμενων διεργασιών
        for j in range(1, i-1, 2):
            sum = schedule[j] + sum
        wait_time[i] = sum
        avg_time = sum + avg_time  # Προσθέτουμε όλους τους χρόνους αναμονής όλων των διεργασιών

    # Διαιρούμε το άθροισμα των χρόνων αναμονής με το σύνολο των διεργασιών
    avg_time = avg_time/(len(schedule)/2)
    # επιστροφή του χρονοδιαγράμματος ,τού συνολικού χρόνου και τοω Μέσο Χρόνο Αναμονής
    return schedule, total_time, avg_time


def simulate_rr(procs):  # εκτέλεση Robin Round
    schedule = deque()  # Αποθήκευση σε ταπλε των time-slot κάθε διεργασίας
    temporary = {}  # Αποθήκευση των αρχικών συνολικών χρόνων κάθε διεργασίας
    avg_time, total_time = 0, 0
    wait_time = {}  # αποθήκευση κάθε χρόνου αναμονής κάθε διεργασίας
    for (np, tp) in procs:
        wait_time[np] = 0
        temporary[np] = tp
        total_time += tp
    while True:
        end_ = 0  # Εάν η μεταβλητή είναι 0 μετά τις συνθήκες η επαναλ. διαδικασία τερματίζει
        for c in temporary:
            if temporary[c] > 0:  # έαν η διεργασία δέν έχει τερματίσει τοτε:
                # Εάν στη διεργασία έχει μείνει περισσότερα απο 2 sec  εκτέλεσης
                if temporary[c] >= 2:
                    schedule.append((c, 2))
                    temporary[c] = temporary[c] - 2
                    end_ += 2
                # Εάν στη διεργασία έχει μείνει 1 sec  εκτέλεσης
                if temporary[c] == 1:
                    schedule.append((c, 1))
                    temporary[c] = 0
                    end_ += 1
                if schedule:
                    # δίνεται το τελευετάιο εκτελεσταίο όνομα διεργασίας και χροόνος εκτέλεσης
                    tn, tt = schedule[-1]
                for k in temporary:
                    if k != c and temporary[k] > 0:
                        # Αύξηση του χρόνου αναμονής όλων των διεργασιών εκτός απο τη c κατά tt
                        wait_time[k] = wait_time[k]+tt
        if end_ == 0:  # Τερματισμός επαναληπτικής διαδικασίας εάν δεν υπάρχει άλλη διαδικασία για εκτέλεση
            break
    for time in wait_time:
        avg_time = wait_time[time] + avg_time
    avg_time = avg_time/len(procs)

    return schedule, total_time, avg_time


def save_schedule(schedule, total_time, name):
    every_time = []
    if isinstance(schedule[0], tuple):
        for nn, nt in schedule:
            for k in range(nt):
                every_time.append(nn)
    else:
        for i in range(1, len(schedule), 2):
            for j in range(schedule[i]):
                every_time.append(schedule[i-1])

    with open(name, mode='w', encoding='utf-8') as f:
        for i in range(len(every_time)):
            f.write(f"t = {i} : {every_time[i]}\n")


procs = read_processes()

print('~~~Using the Robin Round(time-slot :2) method : \n\n')
schedule, total_time, avg_time = simulate_rr(procs)
print(
    f"The total time of the processes is : {total_time} and the avarage time is : {avg_time}")
save_schedule(schedule, total_time, 'schedule_rr.txt')


print('~~~Using the First come first Serve method : \n\n')
schedule, total_time, avg_time = simulate_fcfs(procs)
print(
    f"The total time of the processes is : {total_time} and the avarage time is : {avg_time}\n\n")
save_schedule(schedule, total_time, 'schedule_fcfs.txt')
