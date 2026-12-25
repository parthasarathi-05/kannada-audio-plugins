import json, copy, sys
T = json.load(open('/home/user/kannada-audio-plugins/studio/spec_v2.json'))
SET = {
 'shani': dict(
  where="sitting together on a woven mat on the red-oxide floor of their village house in the evening, a small wooden shelf behind them holding only lit clay sesame-oil lamps; empty floor on Ajji's other side",
  light="Warm glow of small sesame-oil lamps on the shelf behind them, blue dusk at the window.",
  setting="Inside an old village house near Malavalli, Mandya on a Saturday evening: red-oxide floor, woven mat, a small wooden shelf holding only lit clay sesame-oil lamps, blue dusk at the window; story pictures show an old Indian palace, forest and garden; no idols, pictures or writing.",
  look="Soft rounded 3D animated storybook style matching the reference; warm lamplight against blue dusk; story pictures in soft magical haze; vertical 9:16, bottom fifth kept simple for titles.",
  amb="Quiet evening village: crickets, soft lamp flicker; a gentle magical shimmer in story pictures.",
  music="Light original South Indian instrumental, soft flute and gentle veena, slow, always under the voices; no singing.",
  lamp="The lamps stay on the shelf behind them; nobody holds them and Partha never touches a flame."),
 'veranda': dict(
  where="sitting together on the front veranda step (jagali) of their village house at dawn; a fresh rangoli lies on the ground a few steps in front of them",
  light="Soft blue-gold light of early winter dawn in the courtyard.",
  setting="Front courtyard of an old tiled-roof village house near Malavalli, Mandya: red-oxide veranda step with wooden pillars, a mango-leaf toran over the door, a swept yard with a fresh rangoli, a tulasi katte, light mist; no pictures, idols or writing.",
  look="Soft rounded 3D animated storybook style matching the reference; soft blue-gold winter light; picture shots in soft golden haze; vertical 9:16, bottom fifth kept simple for titles.",
  amb="Village morning: birds, a distant temple bell, a soft breeze.",
  music="Soft original devotional-feel instrumental, gentle flute and veena, kept low under speech; no singing.",
  lamp="Partha never goes near any fire or flame."),
 'moon': dict(
  where="sitting together on the front veranda step (jagali) of their village house on a full-moon evening; one small lit clay lamp sits on the tulasi katte a few steps away",
  light="Silvery full-moon light with a warm glow from the small lamp on the tulasi katte.",
  setting="Front courtyard of an old tiled-roof village house near Malavalli, Mandya on a full-moon evening: red-oxide veranda step with wooden pillars, a tulasi katte with one small lit clay lamp, a big full moon above coconut palms; no pictures, idols or writing.",
  look="Soft rounded 3D animated storybook style matching the reference; silvery moonlight with warm lamp glow; story pictures in soft golden haze; vertical 9:16, bottom fifth kept simple for titles.",
  amb="Quiet night village: crickets, a soft breeze, a distant temple bell.",
  music="Soft original devotional-feel instrumental, gentle flute and veena, kept low under speech; no singing.",
  lamp="The only lamp stays on the tulasi katte; nobody holds it and Partha never goes near it."),
 'night': dict(
  where="sitting together on the front veranda step (jagali) of their village house on a cold winter evening, a warm shawl around Partha's shoulders",
  light="Cool blue winter evening light with warm light from the open doorway behind them.",
  setting="Front veranda of an old tiled-roof village house near Malavalli, Mandya on a cold winter evening: red-oxide step, wooden pillars, warm light from the open doorway; ingredient pictures show a village kitchen counter; no pictures, idols or writing.",
  look="Soft rounded 3D animated storybook style matching the reference; cool blue evening with warm doorway glow; ingredient pictures warm and appetising; vertical 9:16, bottom fifth kept simple for titles.",
  amb="Cold quiet evening: crickets, a soft breeze; gentle kitchen sounds in ingredient pictures.",
  music="Light original South Indian instrumental, soft flute, gentle and cosy, under the voices; no singing.",
  lamp="Partha never goes near the stove, fire or anything hot."),
}
def two(st): return f"Vertical medium two-shot: Ajji (bare eyes) on the LEFT and the single boy Partha on the RIGHT, {SET[st]['where']}; only these two people."
EYE = " Ajji's face is exactly like the reference image, her eyes uncovered and clearly visible."
def A(st, i, a, b, ac, dl): return dict(id=i, start_ms=a, end_ms=b, intention="Story beat.", framing=two(st), action="Ajji, the grandmother, " + ac + " and speaks in her low elderly voice; Partha listens silently." + EYE, camera_movement="Slow push-in.", lighting=SET[st]['light'], reference_ids=["duo", "partha"], dialogue=dl, transition="cut")
def P(st, i, a, b, ac, dl, it="Reaction."): return dict(id=i, start_ms=a, end_ms=b, intention=it, framing=two(st), action="Partha, the little boy, " + ac + " and speaks in his small child voice; Ajji is silent." + EYE, camera_movement="Slow push-in.", lighting=SET[st]['light'], reference_ids=["duo", "partha"], dialogue=dl, transition="cut")
def S(st, i, a, b, ac, it="Quiet beat."): return dict(id=i, start_ms=a, end_ms=b, intention=it, framing=two(st), action=ac + " Nobody speaks." + EYE, camera_movement="Locked-off.", lighting=SET[st]['light'], reference_ids=["duo", "partha"], dialogue="", transition="cut")
def B(i, a, b, fr, ac, lt="Soft golden light with gentle haze."): return dict(id=i, start_ms=a, end_ms=b, intention="Picture.", framing="Vertical " + fr + "; no people at all, no idols or deity figures.", action=ac, camera_movement="Slow push-in.", lighting=lt, reference_ids=[], dialogue="", transition="cut")

C = {}
# ---------------- Shani Mahatme Part 2 (Vikramaditya, part 1 of story)
s = 'shani'
C['sh2a'] = dict(st=s, t="Shani Mahatme Part 2a - King Vikramaditya", sp="Partha shot 1; Ajji shots 2 and 4", cta=False, sb=[
 P(s, "q", 0, 2500, "folds his hands eagerly", "ವಿಕ್ರಮಾದಿತ್ಯನ ಕಥೆ ಹೇಳಜ್ಜಿ!", "Hook."),
 A(s, "a", 2500, 7500, "raises her hand like a storyteller", "ಉಜ್ಜಯಿನಿ ಅನ್ನೋ ಊರಲ್ಲಿ ವಿಕ್ರಮಾದಿತ್ಯ ಅನ್ನೋ ದೊಡ್ಡ ರಾಜ ಇದ್ದ."),
 B("palace", 7500, 10000, "wide shot of a grand old Indian palace with domes and flags beside a river at sunset", "Flags flutter and birds fly over the palace.", "Warm sunset light."),
 A(s, "b", 10000, 15000, "counts nine on her fingers", "ಒಂದಿನ ನವಗ್ರಹಗಳು, ನಮ್ಮಲ್ಲಿ ಯಾರು ದೊಡ್ಡೋರು ಅಂತ ಅವನನ್ನ ಕೇಳಿದ್ವು.")])
C['sh2b'] = dict(st=s, t="Shani Mahatme Part 2b - Iron Seat", sp="Ajji shots 2 and 4; Partha shot 3", cta=False, sb=[
 B("thrones", 0, 2500, "wide shot of a palace hall with nine royal seats in a row, the first gold, then silver and other metals, the last a plain black iron seat", "Slow glide along the nine seats ending on the black iron one.", "Warm palace lamplight."),
 A(s, "a", 2500, 8500, "counts on her fingers", "ರಾಜ ಒಂಬತ್ತು ಲೋಹದ ಆಸನ ಇಟ್ಟ. ಶನಿಗೆ ಕೊನೇಲಿ ಕಬ್ಬಿಣದ ಆಸನ ಸಿಕ್ತು."),
 P(s, "p", 8500, 11000, "covers his mouth with both hands", "ಅಯ್ಯೋ! ಆಮೇಲೆ?"),
 A(s, "b", 11000, 15000, "frowns playfully to show anger", "ಶನಿಗೆ ಸಿಟ್ಟು ಬಂತು. ರಾಜನಿಗೆ ಏಳೂವರೆ ವರ್ಷ ಕಷ್ಟ ಶುರು!")])
C['sh2c'] = dict(st=s, t="Shani Mahatme Part 2c - The Horse", sp="Ajji shots 1 and 3; Partha shot 4", cta=False, sb=[
 A(s, "a", 0, 5000, "leans in mysteriously", "ಒಂದಿನ ಒಬ್ಬ ವ್ಯಾಪಾರಿ ರಾಜನಿಗೆ ಚೆಂದದ ಬಿಳಿ ಕುದುರೆ ತಂದ."),
 B("horse", 5000, 8000, "wide shot of a white horse with a royal red saddle galloping away into a dark misty forest, no rider visible", "The horse races away and disappears among the trees.", "Moonlight in the forest."),
 A(s, "b", 8000, 12500, "sweeps her arm far away", "ಆ ಕುದುರೆ ರಾಜನ್ನ ಹೊತ್ಕೊಂಡು ದೂರದ ಕಾಡಿಗೆ ಹಾರಿ ಹೋಯ್ತು."),
 P(s, "p", 12500, 15000, "gasps with wide eyes", "ಅಯ್ಯೋ, ಪಾಪ ರಾಜ!")])
C['sh2d'] = dict(st=s, t="Shani Mahatme Part 2d - Swan and Teaser", sp="Ajji shots 2 and 3; Partha shot 4", cta=True, sb=[
 B("swan", 0, 2500, "close-up of a painted white swan on a palace wall beside a wooden peg holding a pearl necklace", "The painted swan comes alive, stretches its neck and swallows the pearl necklace, then is still again.", "Warm lamplight on the wall."),
 A(s, "a", 2500, 7500, "widens her eyes in wonder", "ಬೇರೆ ಊರಲ್ಲಿ, ಗೋಡೆ ಮೇಲಿದ್ದ ಹಂಸದ ಚಿತ್ರ ಮುತ್ತಿನ ಹಾರ ನುಂಗ್ತು!"),
 A(s, "b", 7500, 11000, "raises one finger with a mysterious smile", "ರಾಜನ್ನ ಕಳ್ಳ ಅಂದ್ರು! ಮುಂದೇನಾಯ್ತು? ಮುಂದಿನ ಶನಿವಾರ."),
 P(s, "cta", 11000, 15000, "turns to camera with a big smile and thumbs up, then both wave", "ಮುಂದಿನ ಕಥೆಗೆ ಲೈಕ್, ಶೇರ್, ಸಬ್‌ಸ್ಕ್ರೈಬ್ ಮಾಡಿ!", "Call to action.")])
# ---------------- Dwadashi parane (21 Dec)
s = 'veranda'
C['dw1'] = dict(st=s, t="Dwadashi 1 - What is Parane", sp="Partha shot 1; Ajji shots 2 and 4", cta=False, sb=[
 P(s, "q", 0, 3000, "rubs his tummy and asks", "ಅಜ್ಜಿ, ಏಕಾದಶಿ ಉಪವಾಸ ಯಾವಾಗ ಮುಗಿಯುತ್ತೆ?", "Hook."),
 A(s, "a", 3000, 8500, "smiles and points to the rising sun", "ಮಾರನೇ ದಿನ ದ್ವಾದಶಿ ಬೆಳಿಗ್ಗೆ ಬೇಗ ಊಟ ಮಾಡ್ತಾರೆ. ಅದೇ ಪಾರಣೆ."),
 B("leaf", 8500, 11000, "top-down shot of a fresh green banana leaf on a red-oxide floor with small heaps of rice, a green leafy stir-fry and a pale green chutney", "Steam rises gently from the rice.", "Soft morning light."),
 A(s, "b", 11000, 15000, "counts on her fingers", "ಈ ಸಲ ದ್ವಾದಶಿ ಡಿಸೆಂಬರ್ ಇಪ್ಪತ್ತೊಂದು, ಸೋಮವಾರ.")])
C['dw2'] = dict(st=s, t="Dwadashi 2 - Agase and Nellikai", sp="Ajji shots 1 and 4; Partha shot 3", cta=False, sb=[
 A(s, "a", 0, 5000, "holds up a bunch of small green leaves and two round green gooseberries", "ದ್ವಾದಶಿ ಪಾರಣೆಗೆ ಅಗಸೆ ಸೊಪ್ಪು, ನೆಲ್ಲಿಕಾಯಿ ಮಾಡೋ ಪದ್ಧತಿ ಇದೆ."),
 B("greens", 5000, 7500, "close-up of a woven basket holding a bunch of small oval agathi leaves and round green Indian gooseberries (amla)", "Water drops glisten on the fresh leaves and gooseberries.", "Soft morning light."),
 P(s, "p", 7500, 10000, "takes a gooseberry and scrunches his face", "ನೆಲ್ಲಿಕಾಯಿ ಹುಳಿ ಅಜ್ಜಿ!"),
 A(s, "b", 10000, 15000, "laughs and pats his head", "ಹುಳಿ ಇದ್ರೂ, ಚಳಿಗಾಲಕ್ಕೆ ತುಂಬಾ ಒಳ್ಳೇದು ಮರಿ.")])
C['dw3'] = dict(st=s, t="Dwadashi 3 - Nellikai Chutney", sp="Ajji shots 1 and 4; Partha shot 2", cta=False, sb=[
 A(s, "a", 0, 5000, "mimes grinding on a stone with both hands", "ನೆಲ್ಲಿಕಾಯಿ, ಕಾಯಿತುರಿ, ಹಸಿಮೆಣಸಿನಕಾಯಿ, ಉಪ್ಪು ಹಾಕಿ ರುಬ್ಬಬೇಕು."),
 P(s, "p", 5000, 7500, "raises his hand excitedly", "ಕಾಯಿತುರಿ ನಾನು ಹಾಕ್ತೀನಿ!"),
 B("grind", 7500, 10500, "close-up of a traditional stone grinder (oralu kallu) with chopped gooseberries, grated coconut and green chillies being ground into a pale green chutney", "The stone pestle turns and the mixture becomes a smooth chutney.", "Soft morning light."),
 A(s, "b", 10500, 15000, "nods", "ಸಾಸಿವೆ, ಕರಿಬೇವಿನ ಒಗ್ಗರಣೆ ಹಾಕಿದ್ರೆ ಚಟ್ನಿ ರೆಡಿ.")])
C['dw4'] = dict(st=s, t="Dwadashi 4 - Banana Leaf and CTA", sp="Ajji shot 2; Partha shot 4", cta=True, sb=[
 B("meal", 0, 2500, "top-down shot of a banana leaf with rice, a green agathi leaf stir-fry, pale green amla chutney and a small bowl of curd", "A spoon of ghee is poured over the rice.", "Soft morning light."),
 A(s, "a", 2500, 8000, "gestures towards an imaginary banana leaf", "ಅನ್ನ, ಅಗಸೆ ಸೊಪ್ಪಿನ ಪಲ್ಯ, ನೆಲ್ಲಿಕಾಯಿ ಚಟ್ನಿ. ದೇವರಿಗೆ ನೈವೇದ್ಯ ಮಾಡಿ ಊಟ."),
 S(s, "pray", 8000, 10000, "Ajji and Partha fold their hands and close their eyes for a moment."),
 P(s, "cta", 10000, 15000, "opens his eyes, smiles at the camera and then both wave", "ದ್ವಾದಶಿ ಶುಭಾಶಯಗಳು! ಲೈಕ್, ಶೇರ್, ಸಬ್‌ಸ್ಕ್ರೈಬ್ ಮಾಡಿ!", "Call to action.")])
# ---------------- Datta Jayanti (23 Dec)
s = 'moon'
C['dt1'] = dict(st=s, t="Datta Jayanti 1 - What is it", sp="Partha shot 1; Ajji shots 2 and 4", cta=False, sb=[
 P(s, "q", 0, 2500, "points up at the full moon", "ಅಜ್ಜಿ, ದತ್ತ ಜಯಂತಿ ಅಂದ್ರೆ ಏನು?", "Hook."),
 A(s, "a", 2500, 8000, "looks at the moon and smiles", "ಮಾರ್ಗಶಿರ ಹುಣ್ಣಿಮೆ, ದತ್ತಾತ್ರೇಯರು ಹುಟ್ಟಿದ ದಿನ. ಈ ಸಲ ಡಿಸೆಂಬರ್ ಇಪ್ಪತ್ಮೂರು."),
 B("moon", 8000, 10500, "wide shot of a huge full moon rising over coconut palms and a quiet village", "Thin clouds drift past the bright moon.", "Silvery moonlight."),
 A(s, "b", 10500, 15000, "raises her hand like a storyteller", "ಅವರು ಅತ್ರಿ ಮಹರ್ಷಿ, ಅನಸೂಯಾದೇವಿಯ ಮಗ.")])
C['dt2'] = dict(st=s, t="Datta Jayanti 2 - Anasuya's test", sp="Ajji shots 1 and 4; Partha shot 3", cta=False, sb=[
 A(s, "a", 0, 5500, "speaks with admiration", "ಅನಸೂಯಾ ತುಂಬಾ ಒಳ್ಳೆಯವಳು. ಅವಳನ್ನ ಪರೀಕ್ಷೆ ಮಾಡೋಕೆ ತ್ರಿಮೂರ್ತಿಗಳು ಬಂದ್ರು."),
 B("ashram", 5500, 8000, "wide shot of a peaceful forest hermitage hut with a thatched roof, a tulasi plant and a small fire pit with no fire, at dusk", "Leaves drift down and a deer walks past.", "Soft golden dusk."),
 P(s, "p", 8000, 10000, "leans forward curiously", "ಆಮೇಲೆ ಏನಾಯ್ತು?"),
 A(s, "b", 10000, 15000, "mimes rocking a cradle gently", "ಅವಳು ತನ್ನ ಶಕ್ತಿಯಿಂದ ಅವರನ್ನ ಪುಟ್ಟ ಮಕ್ಕಳನ್ನಾಗಿ ಮಾಡಿ ತೊಟ್ಟಿಲಲ್ಲಿ ತೂಗಿದಳು!")])
C['dt3'] = dict(st=s, t="Datta Jayanti 3 - Three in one", sp="Partha shot 2; Ajji shots 3 and 5", cta=False, sb=[
 B("cradles", 0, 2500, "three small decorated wooden cradles hanging side by side in a hermitage, gently swinging, glowing with soft golden light, their insides hidden by cloth", "The three cradles swing slowly together.", "Soft golden glow."),
 P(s, "p", 2500, 4500, "laughs happily", "ಮೂರು ತೊಟ್ಟಿಲು!"),
 A(s, "a", 4500, 9500, "brings her three fingers together into one", "ಆಮೇಲೆ ಮೂವರೂ ಖುಷಿಯಾಗಿ, ಅವಳಿಗೆ ಮಗನಾಗಿ ಹುಟ್ಟಿದ್ರು. ಅವರೇ ದತ್ತಾತ್ರೇಯ."),
 B("cow", 9500, 11500, "wide shot of a gentle white cow and four calm dogs resting under a big fig tree at dawn", "The cow flicks its ears and the dogs rest peacefully.", "Soft dawn light."),
 A(s, "b", 11500, 15000, "smiles", "ಅವರ ಜೊತೆ ಒಂದು ಹಸು, ನಾಲ್ಕು ನಾಯಿ ಇರ್ತಾವೆ.")])
C['dt4'] = dict(st=s, t="Datta Jayanti 4 - Ganagapura and CTA", sp="Ajji shot 1; Partha shot 4", cta=True, sb=[
 A(s, "a", 0, 6000, "points into the distance with pride", "ನಮ್ ಕರ್ನಾಟಕದ ಗಾಣಗಾಪುರ ದೊಡ್ಡ ದತ್ತ ಕ್ಷೇತ್ರ. ಆ ದಿನ ಗುರುಚರಿತ್ರೆ ಓದ್ತಾರೆ."),
 B("river", 6000, 8500, "wide shot of a riverside temple town at dawn with stone ghats and small lamps floating on the water", "Lamps float slowly on the river and mist drifts.", "Soft golden dawn."),
 S(s, "pray", 8500, 10000, "Ajji and Partha fold their hands towards the lamp and close their eyes for a moment."),
 P(s, "cta", 10000, 15000, "opens his eyes, smiles at the camera and then both wave", "ದತ್ತ ಜಯಂತಿ ಶುಭಾಶಯಗಳು! ಲೈಕ್, ಶೇರ್, ಸಬ್‌ಸ್ಕ್ರೈಬ್ ಮಾಡಿ!", "Call to action.")])
# ---------------- Winter remedy (turmeric pepper milk)
s = 'night'
C['hm1'] = dict(st=s, t="Ajji Remedy 1 - Cough", sp="Partha shot 1; Ajji shots 2 and 4", cta=False, sb=[
 P(s, "q", 0, 3000, "touches his throat and gives a small cough", "ಅಜ್ಜಿ, ಗಂಟಲು ಕೆರೀತಿದೆ, ಕೆಮ್ಮು ಬರ್ತಿದೆ.", "Hook."),
 A(s, "a", 3000, 8500, "pulls the shawl around Partha lovingly", "ಚಳಿಗಾಲ ಮರಿ. ಮಲಗೋ ಮುಂಚೆ ಅಜ್ಜಿ ಮಾಡೋ ಅರಿಶಿನದ ಹಾಲು ಕುಡಿ."),
 B("milk", 8500, 11000, "close-up of a brass tumbler of warm golden turmeric milk on a wooden stool, gentle wisps of steam", "Steam curls slowly from the golden milk.", "Warm cosy light."),
 A(s, "b", 11000, 15000, "smiles and raises a finger", "ಮಾಡೋದು ತುಂಬಾ ಸುಲಭ. ನೋಡು.")])
C['hm2'] = dict(st=s, t="Ajji Remedy 2 - Turmeric and Pepper", sp="Ajji shots 2 and 4", cta=False, sb=[
 B("boil", 0, 2500, "close-up of milk gently simmering in a small brass pan on a village kitchen stove", "Small bubbles rise at the edge of the milk.", "Warm kitchen light."),
 A(s, "a", 2500, 7500, "shows a small spoon with her fingers", "ಒಂದು ಲೋಟ ಹಾಲಿಗೆ ಕಾಲು ಚಮಚ ಅರಿಶಿನ ಹಾಕ್ಬೇಕು."),
 B("turmeric", 7500, 10000, "close-up of a small spoon of yellow turmeric powder being tipped into simmering milk, swirling golden", "The turmeric swirls and the milk turns golden.", "Warm kitchen light."),
 A(s, "b", 10000, 15000, "pinches her fingers together", "ಎರಡು ಚಿಟಿಕೆ ಕರಿಮೆಣಸಿನ ಪುಡಿ. ಇದು ಕೆಮ್ಮಿಗೆ ಒಳ್ಳೇದು.")])
C['hm3'] = dict(st=s, t="Ajji Remedy 3 - Jaggery", sp="Partha shot 2; Ajji shots 4 and 5", cta=False, sb=[
 B("pepper", 0, 2500, "close-up of black peppercorns being crushed in a small stone mortar", "The pestle crushes the peppercorns into coarse powder.", "Warm kitchen light."),
 P(s, "p", 2500, 5000, "puts on a cute pleading face", "ಸ್ವಲ್ಪ ಸಿಹಿ ಬೇಕಜ್ಜಿ!"),
 B("jaggery", 5000, 7500, "close-up of a small piece of jaggery dropped into golden milk in a brass pan, melting as a spoon stirs", "The jaggery melts as the spoon stirs.", "Warm kitchen light."),
 A(s, "a", 7500, 11000, "laughs softly", "ಸ್ವಲ್ಪ ಬೆಲ್ಲ ಹಾಕು. ಚೆನ್ನಾಗಿ ಕಲಸು."),
 A(s, "b", 11000, 15000, "wags a finger gently", "ಹಾಲು ಉಗುರುಬೆಚ್ಚಗಿರಲಿ, ತುಂಬಾ ಬಿಸಿ ಬೇಡ.")])
C['hm4'] = dict(st=s, t="Ajji Remedy 4 - Doctor note and CTA", sp="Ajji shot 2; Partha shot 4", cta=True, sb=[
 B("cup", 0, 2000, "close-up of a small steel tumbler of golden turmeric milk on a wooden tray beside a few black peppercorns and a piece of jaggery", "A faint wisp of steam rises.", "Warm cosy light."),
 A(s, "a", 2000, 7000, "speaks seriously and kindly", "ಕೆಮ್ಮು ಜಾಸ್ತಿ ದಿನ ಇದ್ರೆ, ಡಾಕ್ಟರ್ ಹತ್ರ ತೋರಿಸ್ಬೇಕು ಮರಿ."),
 S(s, "hug", 7000, 9000, "Partha leans happily against Ajji's shoulder and she wraps the shawl around him."),
 P(s, "cta", 9000, 15000, "smiles at the camera and gives a thumbs up, then both wave", "ಈ ಮದ್ದು ಸೇವ್ ಮಾಡ್ಕೊಳ್ಳಿ! ಲೈಕ್, ಶೇರ್, ಸಬ್‌ಸ್ಕ್ರೈಬ್ ಮಾಡಿ!", "Call to action.")])

OBJ = {'sh': "Ajji tells Partha the Shani Mahatme story of King Vikramaditya on a Saturday evening: ",
       'dw': "Ajji explains Dwadashi parane, the meal that ends the Vaikuntha Ekadashi fast, with agathi leaves and amla chutney: ",
       'dt': "Ajji tells Partha the story of Datta Jayanti on a full-moon evening: ",
       'hm': "Ajji's simple winter home remedy for a mild cough, turmeric-pepper milk with jaggery: "}
CLAIMS = {'sh': ["The Shani Mahatme folk story tells how King Vikramaditya of Ujjain faced seven and a half years of hardship from Shani."],
          'dw': ["Dwadashi parane is the meal the day after Ekadashi that ends the fast; Vaikuntha Ekadashi 2026 is on 20 December, so Dwadashi is 21 December.",
                 "Agathi (agase) leaves and amla (nellikai) are traditionally prepared on Dwadashi in many South Indian homes."],
          'dt': ["Datta Jayanti, the birth of Dattatreya, is on Margashira Purnima, 23 December 2026.",
                 "In the traditional story Anasuya turned the three gods into babies; they were later born as her son Dattatreya.",
                 "Ganagapura in Karnataka is a major Datta kshetra."],
          'hm': ["Warm turmeric milk with a pinch of pepper and jaggery is a common home remedy; a cough that lasts long should be shown to a doctor."]}
k = sys.argv[1]; c = C[k]; st = SET[c['st']]; s = copy.deepcopy(T)
s['blueprint']['selection_reason'] = "Animated grandmother-grandson family video with on-camera Kannada dialogue and short picture shots; no named template fits."
s['brief']['objective'] = OBJ[k[:2]] + c['t']
s['brief']['subject'] = "Fictional cartoon characters Gowri Ajji and her grandson Partha at their village home near Malavalli, Mandya; picture shots show only places and objects."
s['brief']['verified_claims'] = CLAIMS[k[:2]]
s['brief']['call_to_action'] = "Like, share and subscribe, spoken by Partha." if c['cta'] else "none"
s['storyboard'] = c['sb']
s['visual_direction'] = {"concept": "Grandmother explains to her curious grandson in simple words, with short picture shots in between so something changes every few seconds.",
  "setting": st['setting'], "look": st['look'],
  "continuity": "Exactly one Ajji (left) and exactly one Partha (right), together in every people shot, never duplicated, no third person. Ajji: maroon saree, green blouse, silver bun, red kumkum, gold bangles, bare eyes. Partha: LIGHT BLUE half-sleeve shirt, navy shorts."}
s['audio']['voice_direction'] = f"Two voices: Ajji is a 70-year-old grandmother, low warm voice; Partha is a 5-year-old boy, high bright voice. {c['sp']}. Picture shots are silent. Slow, very clear everyday Mandya Kannada."
s['audio']['ambience'] = st['amb']; s['audio']['music'] = st['music']
s['constraints'] = ["Ajji's face matches the reference image exactly in every frame: uncovered eyes, no spectacles of any kind ever.",
 "Only ONE boy exists: Partha appears exactly once, always to the right of Ajji; never a second boy, twin or copy. Exactly one Ajji. Picture shots have no people.",
 st['lamp'], "No deities, idols, statues or pictures of gods anywhere.",
 "Each line is spoken only by the character the action names, in that character's own voice: grandmother low and elderly, boy high and childlike.",
 "Speech must be the exact Kannada lines, clear and conversational; each line spoken entirely within its own shot.",
 "No captions, subtitles, titles, signs, logos or lettering anywhere.",
 "No ginger, no lemon, no green gram; nobody eats on camera." if k[:2] in ('dw', 'hm') else "No food anywhere in the frame.",
 "Nothing violent or scary is shown."]
s['assumptions'] = ["Explains a popular tradition in simple words; picture shots are artistic storybook depictions."]
for x in s['storyboard']:
    assert len(x['framing']) <= 350, (x['id'], len(x['framing']))
    w = len(x['dialogue'].split()); d = (x['end_ms'] - x['start_ms']) / 1000
    assert w <= 3 * d, (x['id'], w, d)
assert s['storyboard'][-1]['end_ms'] == 15000
assert len(s['audio']['voice_direction']) <= 300
json.dump(s, open(f'/home/user/kannada-audio-plugins/studio/spec_{k}.json', 'w'), ensure_ascii=True)
print(k, 'ok', c['t'])
