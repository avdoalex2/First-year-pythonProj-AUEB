# συνάρτηση που μετατρέπει σε πεζά τα κεφαλαία γράμματα
def lowering(content):
    result = ''
    for c in content:
        if c >= 'A' and c <= 'Z':
            result += chr(ord(c)+32)
        else:
            result += c
    return (result)

# συνάρτηση που αποθηκεύει καθε λέξη του περιεχομένου σε μια λίστα


def seperation(content):
    cur_word = ''
    words = []
    for c in content:
        if c=="'": # οι κτητικές μορφές (πχ το s στο king's) δεν είναι λέξεις 
            continue
        if c == ' ' or (c > 'z' or c < 'a'):
            if cur_word != '':
                words.append(cur_word)
                cur_word = ''
        else:
            cur_word += c
    if cur_word != '':
        words.append(cur_word)
    return words

# συνάρτηση που ταξινομεί τα στοιχεία 2 λιστών ,βασισμένη σε μια λίστα


def bubble_sort(l1, l2):
    i = 1
    le = len(l1)-1
    flag = True
    while i <= le and flag:
        j = le
        flag = False
        while j >= i:
            if l2[j-1] < l2[j]:
                l2[j-1], l2[j] = l2[j], l2[j-1]
                l1[j-1], l1[j] = l1[j], l1[j-1]
                flag = True
            j = j-1
        i = i+1
    return l1, l2

# συνάρτηση που εμφανίζει τα στοιχεία 2 λιστών , βασισμένη στην άσκηση


def show_bubble_sort(l1, l2):
    flag = False
    le = len(l1)
    if le >= 10:
        for i in range(10):
            if l2[i] != 0:
                print(f"{i+1} . '{l1[i]}' shown: {l2[i]} times.")
            else:
                flag = True
                break
        if flag:
            print('The file has less than 10 words or 10 characters.')
    else:
        for i in range(le-1):
            print(f"{i+1} . '{l1[i]}' shown : {l2[i]} times.")
        print('The file has less than 10 words or 10 characters.')


# ζήτα το όνομα του αρχείου txt
filename = input('Give the file name :')

try:        # το πρόγραμμα τρέχει ,εφόσον  υπάρχει το αρχείο

    # άνοιγμα και ανάγνωση υπάρχοντος αρχείου
    with open(filename, mode='r', encoding='utf-8') as file:

        content = file.read()
        # μετατροπή όλων των γραμμάτων σε πεζά καλώντας την lowering
        content=lowering(content)

        """ Έυρεση συγχνότητας κάθε γράμματος του αλφαβήτου στο κείμενο """

    # λίστα με πεζά γράμματα αγγλικού αλφαβήτου
    alph = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l',
            'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']

    # δημιουργία λίστας συχνοτήτων των γραμμάτων
    freq = []
    for i in range(26):
        freq.insert(i, 0)
    # Εύρεση συχνοτήτων κάθε γράμματος
    for c in content:
        for i in range(26):
            if c == alph[i]:
                freq[i] += 1
                break

        """Εύρεση της συχνότητας των λέξεων του αρχείου """

    # δημιουργία λίστας με τις λέξεις του κειμένου

    total_words = seperation(content)
    word_freq = []
    words = []
    # βρίσκουμε την συχνότητα των λέξεων του αρχείου
    for c in total_words:
        if c in words:
            k = words.index(c)
            word_freq[k]+=1
        else:
            words.append(c)
            word_freq.append(1)

    """ Ταξινόμηση των λιστών βάση των συχνοτήτων """

    alph, freq = bubble_sort(alph, freq)
    words, word_freq = bubble_sort(words, word_freq ) 
    print('The 10 most shown characters:')
    # εμφάνιση των 10 πιο συχνών γραμμάτων του κειμένου
    show_bubble_sort(alph, freq)

    print('The 10 most shown words :')
    # εμφάνιση των 10 πιο συχνών λέξεων του κειμένου
    show_bubble_sort(words, word_freq)

    # ταξινόμιση των λιστών αλφαβητικά
    freq, alph = bubble_sort(freq, alph)
    alph.reverse()
    freq.reverse()
    word_freq,words = bubble_sort(word_freq,words )
    word_freq.reverse()
    words.reverse()
    # αντιστροφή των λιστών αφού η συνάρτηση bubble_sort ταξινομεί κατα φθίνουσα σειρά

    """Δημιουργία 2 αρχείων txt  με όλα τα γράμματα/λέξεις και τις συχνότητες τους(αλφαβητικά)"""
    filechar = 'characters.txt'
    filewor = 'words.txt'

    with open(filechar, 'w', encoding='utf-8') as object:
        object.write('The frequency of the characters is : \n')
        for i in range(len(alph)):
            object.write(
                f"'{alph[i]}' shown: {freq[i]} times in the text. \n ")

    with open(filewor, 'w', encoding='utf-8') as object:
        object.write('The frequency of the words is : \n')
        for i in range(len(words)):
            object.write(
                f"'{words[i]}' shown: {word_freq[i]} times in the text.\n")
# εάν το αρχείο δεν υπάρχει εμφανίζει κατάληλο μήνυμα
except FileNotFoundError:
    print(f"Sorry the file {filename} does not exist")
