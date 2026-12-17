#!/usr/bin/env python3

input = "robvbvoovbrbrrgbovgbgorgobobgogobbbrrboovrrorrrrrbgrgorbrvororbroobbbooovogrbogbrbbgrborovvooooboorbbbrbbbrbvbvobbbbbbrroogrobvvrbbbrogrbvrborrvvrobbbgbgbororrrvorrvbbbobbrvvogboroobborroogrbbbogoborborbrvrbovboovbvoobobgvbvgrobbrrborrvooovgbrrvobbbooobrrovovvbrovovrrboooroobrrbboboogogvroorborvbrorovrboooroborvrvrobbboobvooovbborvrovbooobbvoobbrobrvvovrbgrobrbrobobrbvorvrogbgvovbbgvroogbogbvrobvooggbooooooororggrbrbbrovvobvogobgoororogbrobboobrgrgoobrrorrorogbrrrvrbrbrrrrrvrrbvorborgrrrrorbvbbrbogovboooooggbooorbogrorobrgvrroogororororgggrbovoggoogbbobbgvrbobgrbvorgbrvogggrorrogrrvogorvrovogoobvobvbvvbbvgbogoobbbobgbrrobrbvboboobbvvbrgrgboorggbroovvgbbbrobovbgboobgrbrbrovrbgoobrbbgooborgbobrrvbrgvboobrorgooroovrobbrbobbobbvoobobbobgbvoobobborogrbgoooobbbbbgobborggrvboorrvvvoobovgrobvbrbobvvgobbvobvrvbbrrgboogvboobbobvbogvrobobogrgborobbbbrobrbbboogrbrgobrorbgbvvgobrrorbobbgbvogoborbvgvvbbbvorgrrorborobboborbbboorvoovvbrbgbrobrrobrogvvoorroboobrrbrrgrgvvrrvbvroroobbrorboogrrgorvboobrvgbobbvbgvvbrvoooboovr"

rainbow ="roygbv"

def make_rdist(c):
	rdist = dict()
	for i in range(len(c)):
		for j in range(len(c)):
			p = c[i] + c[j]
			s = j - i
			if s <= 0:
				s += 6
			rdist[p] = s
	return(rdist)

rdist = make_rdist(rainbow)

def rainbow_dist(c):
	c = "r" + c
	s = 0
	for i in range(len(c)-1):
		p = c[i] + c[i+1]
		s += rdist[p]
	return(s)

print("Part 1:", rainbow_dist(input))



def part2_order(c):
	return(rainbow[0] + rainbow[1:][::-1])

order = part2_order(rainbow)

rank = {val: i for i, val in enumerate(order)}


sortedc = sorted(input, key=lambda x: rank.get(x, len(order)))

print("Part 2:", rainbow_dist("".join(sortedc)))