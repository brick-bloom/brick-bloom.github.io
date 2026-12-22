// Sitedeki günlük mini vakaları Casebound'un kendi motoruyla üretir (tek çözüm motor tarafından doğrulanır).
// Çıktı: <klasör>/<parça>.json (dilden bağımsız) ve <klasör>/<dil>/<parça>.json (isim, oda, ipucu metinleri).
using System.Text.Encodings.Web;
using System.Text.Json;
using Casebound.Engine.Domain;
using Casebound.Engine.Generation;
using Casebound.Engine.Localization;
using Casebound.Engine.Solving;
using Whyseko.PuzzleHub.Modules.Crown;
using Whyseko.PuzzleHub.Modules.Nonogram;

const int Adet = 364, Parca = 28;        // 52 tam hafta: başa dönünce haftanın günleri kaymaz
var baslangic = new DateTime(2026, 12, 22); // site.js tarafındaki 1 numaralı gün ile aynı
string cikti = args[0], kaynak = args[1];
var json = new JsonSerializerOptions { Encoder = JavaScriptEncoder.UnsafeRelaxedJsonEscaping };
var dosyalar = Directory.GetFiles(kaynak, "*.txt").OrderBy(x => x).ToArray();
var diller = dosyalar.Select(f => new LanguageTable(Path.GetFileNameWithoutExtension(f), File.ReadAllText(f))).ToArray();
string Kisa(string kod) => kod.Split('-')[0];

// Mini boy: oyundaki en kolay iki profil, 5x5 (hafta içi) ve 6x6 (hafta sonu).
var mini = DifficultyProfile.All[(int)Difficulty.VeryEasy];
mini.Size = 5; mini.MinRooms = 3; mini.MaxRooms = 5; mini.BlockRatio = 0.13; mini.MinScore = 10; mini.MaxScore = 26;

// Bulmivo'nun Taç bulmacası: 7x7 (hafta içi), 8x8 (hafta sonu); tahminsiz çözülür (motorun mantık puanı 2-3).
if (args.Length > 2 && args[2] == "tac")
{
    var taclar = new CrownPuzzle[Adet];
    Parallel.For(0, Adet, i =>
    {
        int boy = baslangic.AddDays(i).DayOfWeek is DayOfWeek.Saturday or DayOfWeek.Sunday ? 8 : 7;
        for (int ek = 0; ; ek++)
        {
            CrownPuzzle p;
            try { p = new CrownGenerator().Generate(900000 + i * 500 + ek, boy); } catch (InvalidOperationException) { continue; }
            var m = CrownLogicSolver.Solve(p);
            if (m.Solved && m.Score is 2 or 3 && CrownSolver.CountSolutions(p) == 1) { taclar[i] = p; return; }
        }
    });
    if (taclar.Select(p => string.Join(",", p.Regions)).Distinct().Count() != Adet) throw new Exception("yinelenen taç");
    Directory.CreateDirectory(cikti);
    File.WriteAllText(Path.Combine(cikti, "tac.json"), JsonSerializer.Serialize(taclar.Select(p => new { n = p.Size, b = string.Concat(p.Regions), c = p.Solution }), json));
    Console.WriteLine($"{Adet} taç; puan: " + string.Join(" ", taclar.GroupBy(p => CrownLogicSolver.Solve(p).Score).Select(g => $"{g.Key}={g.Count()}")));
    return;
}

// Nonogram: motorun rastgele desenleri, yalnız satır mantığıyla (tahminsiz) çözülenler. s = çözüm, satır satır 0/1.
NonogramPuzzle Nono(int tohum, int boy, int enAz, int enCok)
{
    for (int ek = 0; ; ek++)
    {
        NonogramPuzzle p;
        try { p = new NonogramGenerator().Generate(tohum + ek, boy); } catch (InvalidOperationException) { continue; }
        var r = NonogramRater.Rate(p);
        if (r.Solved && r.Score >= enAz && r.Score <= enCok && NonogramSolver.CountSolutions(p) == 1 && p.RowClues.Concat(p.ColumnClues).All(c => c.Length is > 0 and < 5)) return p;
    }
}
object NonoVeri(NonogramPuzzle p) => new { n = p.Size, s = string.Concat(p.Solution()) };

// 8x8 (hafta içi), 10x10 (hafta sonu)
if (args.Length > 2 && args[2] == "nono")
{
    var nonolar = new NonogramPuzzle[Adet];
    Parallel.For(0, Adet, i => nonolar[i] = Nono(3_000_000 + i * 500, baslangic.AddDays(i).DayOfWeek is DayOfWeek.Saturday or DayOfWeek.Sunday ? 10 : 8, 2, 4));
    if (nonolar.Select(p => p.Id).Distinct().Count() != Adet) throw new Exception("yinelenen nonogram");
    Directory.CreateDirectory(cikti);
    File.WriteAllText(Path.Combine(cikti, "nono.json"), JsonSerializer.Serialize(nonolar.Select(NonoVeri), json));
    Console.WriteLine($"{Adet} nonogram; puan: " + string.Join(" ", nonolar.GroupBy(p => NonogramRater.Rate(p).Score).Select(g => $"{g.Key}={g.Count()}")));
    return;
}

// Yazdırılabilir sayfalar: günlük havuzdakilerden ayrı tohumlar. Çıktı: tac.json, nono.json, vaka.json, vaka-metin.json
bool yazdir = args.Length > 2 && args[2] == "yazdir";
if (yazdir)
{
    var tac = Enumerable.Range(0, 12).AsParallel().AsOrdered().Select(i =>
    {
        for (int ek = 0; ; ek++)
        {
            CrownPuzzle p;
            try { p = new CrownGenerator().Generate(7_000_000 + i * 500 + ek, i < 4 ? 6 : i < 8 ? 7 : 8); } catch (InvalidOperationException) { continue; }
            var m = CrownLogicSolver.Solve(p);
            if (m.Solved && m.Score <= 3 && CrownSolver.CountSolutions(p) == 1) return p;
        }
    }).ToArray();
    var nono = Enumerable.Range(0, 10).AsParallel().AsOrdered().Select(i => Nono(8_000_000 + i * 500, i < 4 ? 8 : i < 8 ? 10 : 15, 1, i < 8 ? 4 : 5)).ToArray();
    Directory.CreateDirectory(cikti);
    File.WriteAllText(Path.Combine(cikti, "tac.json"), JsonSerializer.Serialize(tac.Select(p => new { n = p.Size, b = string.Concat(p.Regions), c = p.Solution }), json));
    File.WriteAllText(Path.Combine(cikti, "nono.json"), JsonSerializer.Serialize(nono.Select(NonoVeri), json));
}

var temalar = ThemeLibrary.All;
int adet = yazdir ? 6 : Adet;
var bulmacalar = new Puzzle[adet];
Parallel.For(0, adet, i =>
{
    var gun = baslangic.AddDays(i).DayOfWeek;
    var zorluk = (yazdir ? i >= 3 : gun is DayOfWeek.Saturday or DayOfWeek.Sunday) ? Difficulty.Easy : Difficulty.VeryEasy;
    for (ulong ek = 0; ; ek++)
    {
        var p = PuzzleGenerator.Generate(new PuzzleSpec { Seed = (yazdir ? 80_000_000UL : 90_000_000UL) + (ulong)i * 1000 + ek, ThemeId = temalar[i * 4 % temalar.Length].Id, Difficulty = zorluk },
            new GeneratorOptions { TimeLimitMs = 600000, MaxAttempts = 400 });
        if (p != null && p.Report.InTargetBand && new ConstraintSolver(p.Board, p.Victim, p.Clues).CountSolutions(3) == 1) { bulmacalar[i] = p; return; }
    }
});
if (bulmacalar.Select(p => p.LayoutHash).Distinct().Count() != adet) throw new Exception("yinelenen vaka");

int[] Sira(Puzzle p)
{
    // Yardım düğmesi kişileri motorun çözüm sırasıyla açar: her adım o ana kadar bilinenlerden çıkar.
    var s = new LogicSolver(p.Board, p.Victim, p.Clues).Solve(3).Steps.Where(x => x.PlacedCell >= 0).Select(x => x.Character).Distinct().ToList();
    if (s.Count != p.CharacterCount) throw new Exception("eksik sıra " + p.Spec);
    return s.ToArray();
}

for (int b = 0; b * Parca < adet; b++)
{
    var dilim = bulmacalar.Skip(b * Parca).Take(Parca).ToArray();
    var veri = dilim.Select(p =>
    {
        var kadro = CaseCast.For(p);
        return new
        {
            t = p.Spec.ThemeId, n = p.Board.Size, oda = p.Board.RoomOf, odalar = p.Board.Rooms.Select(r => r.TypeId),
            esya = p.Board.Furniture.Select(f => new object[] { f.Type.Id, f.Row, f.Col, f.W, f.H, f.Type.Placeable ? 1 : 0, f.W != f.H && f.W == f.Type.H && f.H == f.Type.W ? 1 : 0 }),
            kisi = kadro.Characters.Select(k => (k.Gender == Gender.Female ? "f" : "m") + "_" + k.PoolIndex.ToString("00")),
            kurban = p.Victim, katil = p.Killer, cozum = p.Solution, ipucu = p.Clues.Select(c => new[] { c.Subject, c.Other }), sira = Sira(p),
        };
    });
    Directory.CreateDirectory(cikti);
    File.WriteAllText(Path.Combine(cikti, b + ".json"), JsonSerializer.Serialize(veri, json));
    foreach (var dil in diller)
    {
        var metin = dilim.Select(p =>
        {
            var m = CaseText.Create(p, CaseCast.For(p), dil);
            return new
            {
                ad = m.Title(), isim = Enumerable.Range(0, p.CharacterCount).Select(m.Name), oda = Enumerable.Range(0, p.Board.Rooms.Count).Select(m.RoomName),
                esya = p.Board.Furniture.Select(f => m.FurnitureName(f.Type.Id)), ipucu = p.Clues.Select(m.Clue), son = m.SolvedLine(),
            };
        }).ToArray();
        string d = Path.Combine(cikti, Kisa(dil.Code)); Directory.CreateDirectory(d);
        string s = JsonSerializer.Serialize(metin, json);
        if (s.Contains("\"#") || s.Contains('{' + "s}") || s.Contains("{room") || s.Contains("{furn")) throw new Exception("eksik çeviri: " + dil.Code);
        File.WriteAllText(Path.Combine(d, b + ".json"), s);
    }
}

if (yazdir) return;

// Arayüzde oyunun kendi çevirileri kullanılır.
string[] anahtar = { "ui.daily", "ui.clues", "ui.hint", "ui.share", "ui.victim", "ui.killer", "ui.hints_used", "ui.streak", "ui.tutorial", "ui.time", "ui.solved", "ui.select_character", "tut.1", "tut.2", "tut.3", "tut.4", "tut.5", "tut.6", "tut.7", "ui.mark" };
var arayuz = diller.ToDictionary(d => Kisa(d.Code), d => anahtar.Where(d.Has).ToDictionary(k => k, k => d[k]));
File.WriteAllText(Path.Combine(cikti, "arayuz.json"), JsonSerializer.Serialize(arayuz, json));
Console.WriteLine($"{Adet} vaka, {diller.Length} dil; puan {bulmacalar.Min(p => p.Report.Score)}-{bulmacalar.Max(p => p.Report.Score)}; ipucu {bulmacalar.Average(p => p.Clues.Count):0.0}; tür: " +
    string.Join(" ", bulmacalar.SelectMany(p => p.Clues).GroupBy(c => c.Kind).OrderByDescending(g => g.Count()).Select(g => $"{g.Key}={g.Count()}")));
