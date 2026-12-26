LINE = 'Two drops left? Congrats, you brewed homeopathic coffee. Finish it or make a pot.'

print(LINE)
try:
    import os
    os.makedirs('/output', exist_ok=True)
    open('/output/entry.txt','w').write(LINE+'\n')
except OSError:
    pass
