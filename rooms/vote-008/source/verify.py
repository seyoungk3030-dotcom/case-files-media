"""VOTE 008 proof (스파게티 부러뜨리기): hold a dry spaghetti strand by both ends and bend it until it snaps. It almost
never breaks into just two pieces: when the first crack releases the bent halves, a bending wave runs along each half
and raises the curvature locally above the breaking point, so further cracks follow within microseconds (Audoly &
Neukirch, Phys. Rev. Lett. 95, 095505, 2005; the 'Feynman spaghetti' problem). Two clean pieces need a twist first
(Heisser et al., PNAS 2018), not a plain bend. Answer B: three or more pieces."""
import json, os
ANSWER = 'B'; OPTIONS = {'A': '딱 두 조각', 'B': '세 조각 이상', 'C': '반반이다'}
print('answer', ANSWER)
if __name__ == '__main__':
    json.dump({'answer': ANSWER, 'options': OPTIONS, 'source': 'Audoly & Neukirch 2005, PRL 95 095505',
               'why': '첫 번째로 부러지는 순간 남은 두 토막이 튕기며 휘는 파동이 생겨 또 부러져요. 그래서 대부분 세 조각 이상이 돼요'},
              open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'notes', 'proof.json'), 'w'), ensure_ascii=False, indent=1)
