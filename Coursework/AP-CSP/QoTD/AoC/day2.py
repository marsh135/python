s="ovrvgogrovygooyoggoyyygvyvgogorygrggooyogyrrvggggroogggogrvvgggyvygvogrvvooovggryoooggorgogoygrrrrogvoooyovvvoorvyggyygrooogoooyygyygyvrrvyovgryvggvoryyogvvovyvgryorrrggovygvyvyorrogoroovvyoggyoyyoyovvgovoorgvrrrgooogvgvyrvvvoyyggyvgrvgvryyoyyryvggvrvoryogggogroogvygyorgyyyogrygogyyvoogrgvggoovvgoovygrggyoyrrvogooyrgygogygggogoyvyovoggryvogyovyorggggoggrygooyyooyyygryrvgogggovoororggyogorygggvyryrogoyovgyrvoygogoyvrvvyooyooogvoovvvyoogrroovorrgooggggggovrgoovooryvyyryrorvgvyrgrgrgooygygorogygggovyrvygogyygrrrgggygrooorgovygoryyoyoooyvgygvrvrvgoyoyogygrogyogrogoyvgoroggygvgvoroyvroyrgvoyorrorroygrgovgvooyrrvyrrvgvyovyyoryogrygrrgvygogvyrogvvogyovoygrgvoyggoogovyyygyvyroryrvvvyyyorvygooggrvggrryoyvrrrrgygyoroorgrygyrrgrvgovyoooygrroovyvogyvvvrgvryggyyggryoovyvygrryoroggvrygggoogogyvyrgoggrgoyorrggvgorgvorrorogrovvvoyyygogvggrovvyyvrooyygoygryrgrgrgyogvogoggyovovovrrygrvoogyvrgyvrryvyoyygvvyogyryroyrryvogvogvygyyrvgoovrgoogygyyvogoovorrgyyyyvgggvrovgooovvrororvvoyrvogvgovovryvgygoygogggggvgvygooyovyr"
colors = "roygbv"
p = 0
d = 0
for instruction in s:
    p = (p + 1) % 6
    d += 1
    while colors[p] != instruction:
        p = (p + 1) % 6
        d += 1

print("Part One:", d)

counts = {
    'r': 0,
    'o': 0,
    'y': 0,
    'g': 0,
    'b': 0,
    'v': 0
}

for c in s:
    counts[c] += 1

p = 0
d = 0

new_program = ""

while sum(counts.values()) > 0:
    for distance in range(6, 0, -1):
        target = (p + distance) % 6
        color = colors[target]
        if counts[color] > 0:
            d += distance
            counts[color] -= 1
            p = target
            new_program += color
            break

print("Part Two:", d)
print("Rearranged program:", new_program)