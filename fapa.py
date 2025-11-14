fapadict = open("bomify.txt", "r", encoding='utf-8').read().splitlines()
with open("fapadict.txt", "w", encoding="utf-8")as output:
    output.write("# Gboard Dictionary version:2\n")
    output.write("# Gboard Dictionary format:shortcut	word	language_tag	pos_tag\n")
    for word in fapadict:
        shortcut,native = [part.strip() for part in word.split(',',1)]
        output.write(f'{shortcut}	{native}	fa-IR	\n')
        print(f'{shortcut}	{native}	fa-IR	')
    

