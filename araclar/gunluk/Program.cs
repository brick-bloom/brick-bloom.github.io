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
using Whyseko.PuzzleHub.Modules.Grid;
using Whyseko.PuzzleHub.Modules.Hashi;
using Whyseko.PuzzleHub.Modules.Sudoku;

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

// Sudoku 9x9, Binairo 8x8/10x10, Köprüler 7x7/8x8 (hafta içi/hafta sonu). Hepsi tek çözümlü ve tahminsiz çözülür.
if (args.Length > 2 && args[2] is "sudoku" or "ikili" or "kopru")
{
    bool HaftaSonu(int i) => baslangic.AddDays(i).DayOfWeek is DayOfWeek.Saturday or DayOfWeek.Sunday;
    var veri = new object[Adet]; var iz = new string[Adet]; var puan = new int[Adet]; string tur = args[2];
    Parallel.For(0, Adet, i =>
    {
        for (int ek = 0; ; ek++)
        {
            int tohum = (tur == "sudoku" ? 11_000_000 : tur == "ikili" ? 12_000_000 : 13_000_000) + i * 500 + ek; bool son = HaftaSonu(i);
            try
            {
                if (tur == "sudoku")
                {
                    // Hafta içi tek adayla biter; hafta sonu blok-satır kesişimi ya da ikililer de gerekir.
                    var p = new SudokuGenerator().Generate(tohum, 9, son ? 30 : 36); var z = SudokuRater.Grade(p.Givens, 9);
                    if (!z.Solved || (son ? z.Score is < 2 or > 4 : z.Score > 2) || SudokuSolver.CountSolutions(p.Givens, 9, 2) != 1) continue;
                    iz[i] = string.Concat(p.Givens); puan[i] = z.Score; veri[i] = new { g = iz[i], s = string.Concat(p.Solution) }; return;
                }
                if (tur == "ikili")
                {
                    int n = son ? 10 : 8; var p = new BinairoGenerator().Generate(tohum, n, son ? 3 : 2); var g = p.Givens();
                    if (!GridHuman.Solves(g, p.SolutionCopy(), x => GridHuman.Binairo(x, n)) || BinairoSolver.Solve(g, n, 2, null).Count != 1) continue;
                    iz[i] = string.Concat(g); puan[i] = g.Count(x => x != 0); veri[i] = new { n, g = iz[i], s = string.Concat(p.SolutionCopy()) }; return;
                }
                {
                    int n = son ? 8 : 7; var p = new HashiGenerator().Generate(tohum, n, son ? 3 : 2);
                    if (p.GivenCopy().Any(x => x >= 0) || p.IslandCount < (son ? 11 : 8) || HashiSolver.Solve(p.IslandsCopy(), n, p.Pairs, p.GivenCopy(), 2).Count != 1) continue;
                    iz[i] = string.Concat(p.IslandsCopy()); puan[i] = p.IslandCount;
                    veri[i] = new { n, a = iz[i], k = p.Pairs.Select((x, j) => new[] { x.A, x.B, p.Solution(j) }) }; return;
                }
            }
            catch (InvalidOperationException) { }
        }
    });
    if (iz.Distinct().Count() != Adet) throw new Exception("yinelenen " + tur);
    Directory.CreateDirectory(cikti);
    File.WriteAllText(Path.Combine(cikti, tur + ".json"), JsonSerializer.Serialize(veri, json));
    Console.WriteLine($"{Adet} {tur}; " + string.Join(" ", puan.GroupBy(x => x).OrderBy(g => g.Key).Select(g => $"{g.Key}={g.Count()}")));
    return;
}

// Yazdırılabilir Sudoku, Binairo ve Köprüler: tek dosya (yazdir-izgara.json), günlük havuzdan ayrı tohumlar.
if (args.Length > 2 && args[2] == "yazdir-izgara")
{
    T Dene<T>(int tohum, Func<int, T> uret) where T : class { for (int ek = 0; ; ek++) try { if (uret(tohum + ek) is { } x) return x; } catch (InvalidOperationException) { } }
    var su = Enumerable.Range(0, 8).AsParallel().AsOrdered().Select(i => Dene(21_000_000 + i * 500, t =>
    {
        var p = new SudokuGenerator().Generate(t, 9, i < 4 ? 36 : 30); var z = SudokuRater.Grade(p.Givens, 9);
        return z.Solved && (i < 4 ? z.Score <= 2 : z.Score is >= 2 and <= 4) && SudokuSolver.CountSolutions(p.Givens, 9, 2) == 1 ? (object)new { g = string.Concat(p.Givens), s = string.Concat(p.Solution) } : null;
    })).ToArray();
    var cozumler = new HashSet<string>();
    var bi = Enumerable.Range(0, 12).Select(i => Dene(22_000_000 + i * 500, t =>
    {
        int n = 6 + i / 4 * 2; var p = new BinairoGenerator().Generate(t, n, 1 + i / 4); var g = p.Givens();
        if (!cozumler.Add(string.Concat(p.SolutionCopy()))) return null; // 6×6'da az çözüm var: aynı çözüm iki kez basılmasın
        return GridHuman.Solves(g, p.SolutionCopy(), x => GridHuman.Binairo(x, n)) && BinairoSolver.Solve(g, n, 2, null).Count == 1 ? (object)new { n, g = string.Concat(g), s = string.Concat(p.SolutionCopy()) } : null;
    })).ToArray();
    var ko = Enumerable.Range(0, 12).AsParallel().AsOrdered().Select(i => Dene(23_000_000 + i * 500, t =>
    {
        int n = new[] { 7, 8, 10 }[i / 4]; var p = new HashiGenerator().Generate(t, n, 1 + i / 4);
        return p.GivenCopy().All(x => x < 0) && p.IslandCount >= n && HashiSolver.Solve(p.IslandsCopy(), n, p.Pairs, p.GivenCopy(), 2).Count == 1
            ? (object)new { n, a = string.Concat(p.IslandsCopy()), k = p.Pairs.Select((x, j) => new[] { x.A, x.B, p.Solution(j) }) } : null;
    })).ToArray();
    File.WriteAllText(Path.Combine(cikti, "yazdir-izgara.json"), JsonSerializer.Serialize(new { sudoku = su, ikili = bi, kopru = ko }, json));
    return;
}

// Alıştırma: her tür için üç seviye (kolay, orta, zor), seviye başına 60 bulmaca. Günlük ve yazdırılan havuzdan ayrı tohumlar.
if (args.Length > 2 && args[2] == "alistirma")
{
    const int Kac = 60;
    Directory.CreateDirectory(cikti);
    void Uret(string ad, int taban, Func<int, int, (string iz, object veri)?> uret)
    {
        var veri = new object[3][];
        for (int sev = 0; sev < 3; sev++)
        {
            var bulunan = new (string iz, object veri)[Kac]; int v = sev;
            Parallel.For(0, Kac, new ParallelOptions { MaxDegreeOfParallelism = Math.Max(1, Environment.ProcessorCount - 3) }, i =>
            {
                for (int ek = 0; ; ek++) try { if (uret(v, taban + v * 1_000_000 + i * 5000 + ek) is { } x) { bulunan[i] = x; return; } } catch (InvalidOperationException) { }
            });
            if (bulunan.Select(x => x.iz).Distinct().Count() != Kac) throw new Exception($"yinelenen {ad} {v}");
            veri[v] = bulunan.Select(x => x.veri).ToArray();
        }
        File.WriteAllText(Path.Combine(cikti, ad + ".json"), JsonSerializer.Serialize(veri, json));
        Console.WriteLine($"{ad} tamam");
    }
    Uret("tac", 31_000_000, (v, t) =>
    {
        var p = new CrownGenerator().Generate(t, 6 + v); var z = CrownLogicSolver.Solve(p);
        return z.Solved && (v < 2 ? z.Score <= 3 : z.Score is 3 or 4) && CrownSolver.CountSolutions(p) == 1 ? (string.Concat(p.Regions), new { n = p.Size, b = string.Concat(p.Regions), c = p.Solution }) : null;
    });
    Uret("nono", 35_000_000, (v, t) =>
    {
        var p = new NonogramGenerator().Generate(t, new[] { 5, 8, 10 }[v]); var z = NonogramRater.Rate(p);
        return z.Solved && z.Score <= 4 && NonogramSolver.CountSolutions(p) == 1 && p.RowClues.Concat(p.ColumnClues).All(c => c.Length is > 0 and < 5) ? (string.Concat(p.Solution()), NonoVeri(p)) : null;
    });
    Uret("sudoku", 39_000_000, (v, t) =>
    {
        var p = new SudokuGenerator().Generate(t, 9, new[] { 42, 34, 28 }[v]); var z = SudokuRater.Grade(p.Givens, 9);
        if (!z.Solved || (v < 2 ? z.Score > 2 : z.Score is < 2 or > 4) || SudokuSolver.CountSolutions(p.Givens, 9, 2) != 1) return null;
        return (string.Concat(p.Givens), new { g = string.Concat(p.Givens), s = string.Concat(p.Solution) });
    });
    Uret("ikili", 43_000_000, (v, t) =>
    {
        int n = 6 + 2 * v; var p = new BinairoGenerator().Generate(t, n, 1 + v); var g = p.Givens();
        if (!GridHuman.Solves(g, p.SolutionCopy(), x => GridHuman.Binairo(x, n)) || BinairoSolver.Solve(g, n, 2, null).Count != 1) return null;
        return (string.Concat(g), new { n, g = string.Concat(g), s = string.Concat(p.SolutionCopy()) });
    });
    Uret("kopru", 47_000_000, (v, t) =>
    {
        int n = new[] { 7, 8, 10 }[v]; var p = new HashiGenerator().Generate(t, n, 1 + v);
        if (p.GivenCopy().Any(x => x >= 0) || p.IslandCount < n || HashiSolver.Solve(p.IslandsCopy(), n, p.Pairs, p.GivenCopy(), 2).Count != 1) return null;
        return (string.Concat(p.IslandsCopy()), new { n, a = string.Concat(p.IslandsCopy()), k = p.Pairs.Select((x, j) => new[] { x.A, x.B, p.Solution(j) }) });
    });
    return;
}

int[] Sira(Puzzle p)
{
    // Yardım düğmesi kişileri motorun çözüm sırasıyla açar: her adım o ana kadar bilinenlerden çıkar.
    var s = new LogicSolver(p.Board, p.Victim, p.Clues).Solve(3).Steps.Where(x => x.PlacedCell >= 0).Select(x => x.Character).Distinct().ToList();
    if (s.Count != p.CharacterCount) throw new Exception("eksik sıra " + p.Spec);
    return s.ToArray();
}

object VakaVeri(Puzzle p)
{
    var kadro = CaseCast.For(p);
    return new
    {
        t = p.Spec.ThemeId, n = p.Board.Size, oda = p.Board.RoomOf, odalar = p.Board.Rooms.Select(r => r.TypeId),
        esya = p.Board.Furniture.Select(f => new object[] { f.Type.Id, f.Row, f.Col, f.W, f.H, f.Type.Placeable ? 1 : 0, f.W != f.H && f.W == f.Type.H && f.H == f.Type.W ? 1 : 0 }),
        kisi = kadro.Characters.Select(k => (k.Gender == Gender.Female ? "f" : "m") + "_" + k.PoolIndex.ToString("00")),
        kurban = p.Victim, katil = p.Killer, cozum = p.Solution, ipucu = p.Clues.Select(c => new[] { c.Subject, c.Other }), sira = Sira(p),
    };
}

object VakaMetin(Puzzle p, LanguageTable dil)
{
    var m = CaseText.Create(p, CaseCast.For(p), dil);
    return new
    {
        ad = m.Title(), isim = Enumerable.Range(0, p.CharacterCount).Select(m.Name), oda = Enumerable.Range(0, p.Board.Rooms.Count).Select(m.RoomName),
        esya = p.Board.Furniture.Select(f => m.FurnitureName(f.Type.Id)), ipucu = p.Clues.Select(m.Clue), son = m.SolvedLine(),
    };
}

void MetinDenetle(string s, LanguageTable dil)
{
    if (s.Contains("\"#") || s.Contains('{' + "s}") || s.Contains("{room") || s.Contains("{furn")) throw new Exception("eksik çeviri: " + dil.Code);
}

Puzzle VakaUret(ulong tohum, int tema, Difficulty zorluk)
{
    for (ulong ek = 0; ; ek++)
    {
        var p = PuzzleGenerator.Generate(new PuzzleSpec { Seed = tohum + ek, ThemeId = ThemeLibrary.All[tema % ThemeLibrary.All.Count()].Id, Difficulty = zorluk }, new GeneratorOptions { TimeLimitMs = 600000, MaxAttempts = 400 });
        if (p != null && p.Report.InTargetBand && new ConstraintSolver(p.Board, p.Victim, p.Clues).CountSolutions(3) == 1) return p;
    }
}

void Yaz(string yol, object veri) { Directory.CreateDirectory(Path.GetDirectoryName(yol)!); File.WriteAllText(yol, JsonSerializer.Serialize(veri, json)); }
void VakaYaz(string ad, Puzzle[] p) // <cikti>/<ad>.json ve <cikti>/<dil>/<ad>.json; tek vakada liste değil nesne
{
    Yaz(Path.Combine(cikti, ad + ".json"), p.Length == 1 ? VakaVeri(p[0]) : p.Select(VakaVeri).ToArray());
    foreach (var dil in diller)
    {
        string y = Path.Combine(cikti, Kisa(dil.Code), ad + ".json");
        Yaz(y, p.Length == 1 ? VakaMetin(p[0], dil) : p.Select(x => VakaMetin(x, dil)).ToArray()); MetinDenetle(File.ReadAllText(y), dil);
    }
}

// Seviyeli vakalar (alıştırma): 5×5, 6×6 ve 6×6 zor; seviye başına 60. Çıktı casebound/practice/veri/<seviye>.json
if (args.Length > 2 && args[2] == "alistirma-vaka")
{
    var hepsi = new Puzzle[180];
    Parallel.For(0, 180, new ParallelOptions { MaxDegreeOfParallelism = Math.Max(1, Environment.ProcessorCount - 3) }, i =>
        hepsi[i] = VakaUret(60_000_000UL + (ulong)i * 1000, i + i / 60, new[] { Difficulty.VeryEasy, Difficulty.Easy, Difficulty.Normal }[i / 60]));
    if (hepsi.Select(p => p.LayoutHash).Distinct().Count() != 180) throw new Exception("yinelenen vaka");
    for (int sev = 0; sev < 3; sev++) VakaYaz((sev + 1).ToString(), hepsi.Skip(sev * 60).Take(60).ToArray());
    Console.WriteLine("vaka puanı: " + string.Join(" ", Enumerable.Range(0, 3).Select(v => hepsi.Skip(v * 60).Take(60).Min(p => p.Report.Score) + "-" + hepsi.Skip(v * 60).Take(60).Max(p => p.Report.Score))));
    return;
}

// Haftanın büyük bulmacası: 54 hafta, altı tür sırayla (gunluk.js'teki HAFTA_SIRA ile aynı). Çıktı weekly/veri/<0-53>.json
if (args.Length > 2 && args[2] == "haftalik")
{
    var iz = new string[54];
    Parallel.For(0, 54, new ParallelOptions { MaxDegreeOfParallelism = Math.Max(1, Environment.ProcessorCount - 3) }, i =>
    {
        int t0 = 50_000_000 + i * 20_000;
        if (i % 6 == 1) { var v = VakaUret(70_000_000UL + (ulong)i * 1000, i / 6 * 3 + 1, Difficulty.Hard); iz[i] = v.LayoutHash.ToString()!; VakaYaz(i.ToString(), new[] { v }); return; }
        for (int t = t0; ; t++) try
        {
            object? veri = null;
            if (i % 6 == 0)
            {
                var p = new NonogramGenerator().Generate(t, 12); var r = NonogramRater.Rate(p);
                if (r.Solved && NonogramSolver.CountSolutions(p) == 1 && p.RowClues.Concat(p.ColumnClues).All(c => c.Length is > 0 and < 6)) { veri = NonoVeri(p); iz[i] = p.Id; }
            }
            else if (i % 6 == 2)
            {
                var p = new SudokuGenerator().Generate(t, 9, 26); var z = SudokuRater.Grade(p.Givens, 9);
                if (z.Solved && z.Score >= 3 && SudokuSolver.CountSolutions(p.Givens, 9, 2) == 1) veri = new { g = iz[i] = string.Concat(p.Givens), s = string.Concat(p.Solution) };
            }
            else if (i % 6 == 3)
            {
                var p = new CrownGenerator().Generate(t, 9); var z = CrownLogicSolver.Solve(p);
                if (z.Solved && CrownSolver.CountSolutions(p) == 1) veri = new { n = 9, b = iz[i] = string.Concat(p.Regions), c = p.Solution };
            }
            else if (i % 6 == 4)
            {
                var p = new BinairoGenerator().Generate(t, 12, 3); var g = p.Givens();
                if (GridHuman.Solves(g, p.SolutionCopy(), x => GridHuman.Binairo(x, 12)) && BinairoSolver.Solve(g, 12, 2, null).Count == 1) veri = new { n = 12, g = iz[i] = string.Concat(g), s = string.Concat(p.SolutionCopy()) };
            }
            else
            {
                var p = new HashiGenerator().Generate(t, 12, 3);
                if (p.GivenCopy().All(x => x < 0) && p.IslandCount >= 18 && HashiSolver.Solve(p.IslandsCopy(), 12, p.Pairs, p.GivenCopy(), 2).Count == 1)
                    veri = new { n = 12, a = iz[i] = string.Concat(p.IslandsCopy()), k = p.Pairs.Select((x, j) => new[] { x.A, x.B, p.Solution(j) }) };
            }
            if (veri != null) { Yaz(Path.Combine(cikti, i + ".json"), veri); return; }
        }
        catch (InvalidOperationException) { }
    });
    if (iz.Distinct().Count() != 54) throw new Exception("yinelenen hafta");
    Console.WriteLine("54 hafta");
    return;
}

// Sınıf paketi: küçük boylu, kolay bulmacalar. Çıktı: <cikti>/sinif.json
if (args.Length > 2 && args[2] == "sinif")
{
    T[] Topla<T>(int kac, int taban, Func<int, (string iz, T veri)?> uret) { var g = new HashSet<string>(); var l = new List<T>(); for (int t = taban; l.Count < kac; t++) try { if (uret(t) is { } x && g.Add(x.iz)) l.Add(x.veri); } catch (InvalidOperationException) { } return l.ToArray(); }
    (string, object)? Su(int t, int n, int ip) { var p = new SudokuGenerator().Generate(t, n, ip); return SudokuSolver.CountSolutions(p.Givens, n, 2) == 1 ? (string.Concat(p.Solution), new { g = string.Concat(p.Givens), s = string.Concat(p.Solution) }) : null; }
    Yaz(Path.Combine(cikti, "sinif.json"), new
    {
        sudoku4 = Topla(6, 54_000_000, t => Su(t, 4, 7)), sudoku6 = Topla(4, 54_100_000, t => Su(t, 6, 18)),
        nono = Topla(4, 54_200_000, t => { var p = new NonogramGenerator().Generate(t, 5); return NonogramRater.Rate(p).Solved && NonogramSolver.CountSolutions(p) == 1 && p.RowClues.Concat(p.ColumnClues).All(c => c.Length > 0) ? (string.Concat(p.Solution()), NonoVeri(p)) : ((string, object)?)null; }),
        tac = Topla(4, 54_300_000, t => { var p = new CrownGenerator().Generate(t, 6); var z = CrownLogicSolver.Solve(p); return z.Solved && z.Score <= 2 && CrownSolver.CountSolutions(p) == 1 ? (string.Concat(p.Regions), (object)new { n = 6, b = string.Concat(p.Regions), c = p.Solution }) : ((string, object)?)null; }),
        ikili = Topla(4, 54_400_000, t => { var p = new BinairoGenerator().Generate(t, 6, 1); var g = p.Givens(); return BinairoSolver.Solve(g, 6, 2, null).Count == 1 ? (string.Concat(p.SolutionCopy()), (object)new { n = 6, g = string.Concat(g), s = string.Concat(p.SolutionCopy()) }) : ((string, object)?)null; }),
        kopru = Topla(4, 54_500_000, t => { var p = new HashiGenerator().Generate(t, 7, 1); return p.GivenCopy().All(x => x < 0) && p.IslandCount <= 10 && HashiSolver.Solve(p.IslandsCopy(), 7, p.Pairs, p.GivenCopy(), 2).Count == 1 ? (string.Concat(p.IslandsCopy()), (object)new { n = 7, a = string.Concat(p.IslandsCopy()), k = p.Pairs.Select((x, j) => new[] { x.A, x.B, p.Solution(j) }) }) : ((string, object)?)null; }),
    });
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

for (int b = 0; b * Parca < adet; b++)
{
    var dilim = bulmacalar.Skip(b * Parca).Take(Parca).ToArray();
    var veri = dilim.Select(VakaVeri);
    Directory.CreateDirectory(cikti);
    File.WriteAllText(Path.Combine(cikti, b + ".json"), JsonSerializer.Serialize(veri, json));
    foreach (var dil in diller)
    {
        var metin = dilim.Select(p => VakaMetin(p, dil)).ToArray();
        string d = Path.Combine(cikti, Kisa(dil.Code)); Directory.CreateDirectory(d);
        string s = JsonSerializer.Serialize(metin, json);
        MetinDenetle(s, dil);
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
