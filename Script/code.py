import re  # עבודה עם ביטויים רגולריים

# פתיחת קובץ קלט ופלט
file1 = open("Data/orf_trans_all.fa.txt", "r")
file2 = open("Result/list.txt", "w")

gene = ""           
protein_name = ""   
count = 0           

def check_gene(sequence, name_to_print):
    # בדיקה שהרצף אינו ריק
    if not sequence:
        return 
    
    # בדיקה אם הרצף מסתיים ב-KDEL (עם או בלי '*')
    if re.search(r"KDEL\*?$", sequence):
        global count
        count += 1
        file2.write(name_to_print + "\n")


# מעבר על הקובץ שורה-שורה
for line in file1:
    line = line.rstrip("\n")
    
    if line.startswith(">"):  # התחלה של חלבון חדש
        if gene != "":
            check_gene(gene, protein_name)
        
        protein_name = line
        gene = ""
    else:
        gene += line  # צבירת הרצף


# בדיקה אחרונה לחלבון האחרון בקובץ
check_gene(gene, protein_name)

# כתיבת סיכום
file2.write("\n")
file2.write(f"Number of proteins containing KDEL Motif:  {count}\n")

# סגירת קבצים
file1.close()
file2.close()
