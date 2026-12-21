import re
SHORT='в|во|на|с|со|к|ко|и|а|но|о|об|обо|у|по|за|из|от|до|для|не|ни|же|бы|ли|я|мы|вы|при|под|над|без|про'
RX=re.compile(r'(?<![0-9A-Za-zА-Яа-яЁё\-‑])('+SHORT+r') +(?=\S)',re.I)
def typo(doc):
    out=[];skip=False
    for part in re.split(r'(<[^>]+>)',doc):
        if part.startswith('<'):
            t=part[1:8].lower()
            if t.startswith(('script','style')): skip=True
            elif t.startswith(('/script','/style')): skip=False
            out.append(part)
        else:
            out.append(part if skip else RX.sub(lambda m:m.group(1)+'&nbsp;',part))
    return ''.join(out)
