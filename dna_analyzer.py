# the dna sequence analyser 
# This program will take a dna sequence 
#  analyse it for various properties such as GC content, AT content, and the presence of specific motifs.

# putting on valid sequences so that the user enters the correct sequence
valid_sequence = ['A','T','C','G']
# letting the user enter the sequence 
sequence = input("Please enter the DNA sequence (containing only A, T, G, C): ").upper()
if not sequence or not set(sequence).issubset(valid_sequence):
   print("The sequence is not a  valid sequence")
else:
    print("The sequence is a valid sequence")
# choice of finiding a motif sequence in the dna sequence 
choice = input("Do you want to find a motif sequence in the DNA sequence? (yes/no): ").strip().lower()

if choice in ("yes", "y"):          
    motif = input("Enter the motif sequence to find in the DNA sequence (containing only A, T, G, C): ").strip().upper()
    if not motif or not set(motif).issubset(valid_sequence):
        print("Enter valid motif sequence")
    else:
        # Finding the motif count and 1-based positions in the DNA sequence
        count_motif = sequence.count(motif)
        motif_positions = []

        for i in range(len(sequence) - len(motif) + 1):
            if sequence[i:i + len(motif)] == motif:
                motif_positions.append(i + 1)

        if count_motif > 0:
            print(f"The motif '{motif}' was found {count_motif} times in the DNA sequence.")
            print(f"Positions for '{motif}': {motif_positions}")
        else:
            print(f"The motif '{motif}' was not found in the DNA sequence.")
else:
    print("No motif search will be performed.")
# counting the GC  content and the AT Content and the number of each bases along with the melting temperature 
total_length = len( sequence)
count_a = sequence.count('A')
count_t = sequence.count('T')
count_g = sequence.count('G')
count_c = sequence.count('C')
# counting the GC content and the AT content 
gc_content = ( count_g + count_c)/total_length *100
at_content = ( count_a + count_t)/total_length *100
# counting the melting temperature 
melting_temp = 2*( count_a + count_t) + 4*(count_g + count_c)
# now printing the final results 
print(f"\n ANALYSIS OF THE DNA SEQUENCE \n")
print(f" total length of the sequence : {total_length} bp")
print(f" number of Adenine Bases : { count_a}")
print(f" number of thymine Bases : { count_t}")
print(f" number of Cytosine Bases : { count_c}")
print(f" number of  Guanine Bases : { count_g}")
print(f" GC percent : { gc_content:.2f}%")
print(f" AT percent : { at_content:.2f}%")
print(f" Melting Temperature : { melting_temp:.2f}°C")


 
