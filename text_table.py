#!/usr/bin/env python3
"""ASCII table formatter — zero deps."""
def table(headers, rows, align='left'):
    widths=[len(h) for h in headers]
    for row in rows:
        for i,cell in enumerate(row): widths[i]=max(widths[i],len(str(cell)))
    def fmt(cell, w):
        s=str(cell)
        if align=='right': return s.rjust(w)
        if align=='center': return s.center(w)
        return s.ljust(w)
    sep='+-'+'-+-'.join('-'*w for w in widths)+'-+'
    hdr='| '+' | '.join(fmt(h,w) for h,w in zip(headers,widths))+' |'
    lines=[sep,hdr,sep]
    for row in rows:
        lines.append('| '+' | '.join(fmt(c,w) for c,w in zip(row,widths))+' |')
    lines.append(sep)
    return '\n'.join(lines)

def test():
    t=table(["Name","Age","City"],[["Alice",30,"NYC"],["Bob",25,"LA"],["Charlie",35,"Chicago"]])
    assert "+---" in t; assert "Alice" in t
    print(t); print("All tests passed!")
if __name__=="__main__": test()
