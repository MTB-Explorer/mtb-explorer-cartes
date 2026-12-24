import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import fusionner as f

def ev(**k):
    b = dict(nom='Roc Test', pays='FR', cat='vtt', type='course', lat=43.0, lon=5.0, importance=2,
             site='https://x.fr', source='https://x.fr', datesConfirmees=True, debut='2027-05-01', fin='2027-05-02', verifieLe='2026-12-01')
    b.update(k); return f.clean(b, 't')

def test_annulation_sans_preuve_ignoree():
    base = ev(); f.merge_into(base, ev(statut='annule'))
    assert base.get('statut') != 'annule'

def test_annulation_avec_preuve():
    base = ev(); f.merge_into(base, ev(statut='annule', preuve='https://ffc.fr/annulation'))
    assert base['statut'] == 'annule'

def test_dedoublonnage_et_idempotence():
    a, b = ev(), ev(source='https://y.fr', site='https://y.fr')
    assert f.same(a, b)
    f.merge_into(a, b); f.merge_into(a, b)
    assert a['aussi'] == ['https://y.fr']

def test_meme_lieu_disciplines_differentes_non_fusionnees():
    assert not f.same(ev(cat='descente', disciplines=['descente']), ev(nom='Roc Test XCO', cat='xc', disciplines=['xc']))
