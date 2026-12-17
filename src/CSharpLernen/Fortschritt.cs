#nullable disable
using System.IO;
using CSharpLernen.Engine;
using DevSuite.Speicherung;
using System.Text.Json;
using System.Text.Json.Nodes;

namespace CSharpLernen;

/// <summary>Alles, was sich die App merkt. Lernstand → fortschritt.json am gewählten Speicherort (Standard %AppData%\CSharpLernen),
/// lokale Einstellungen → %AppData%\CSharpLernen\einstellungen.json.</summary>
public sealed class Fortschritt
{
    public HashSet<string> GeloesteAufgaben { get; set; } = new();
    /// <summary>Zuletzt geschriebener Code je Aufgabe (Schlüssel = Aufgaben-Id, "bsp:Lektion" oder "spielwiese").</summary>
    public Dictionary<string, string> Code { get; set; } = new();
    public Dictionary<Guid, string> EigeneProjekte { get; set; } = new();
    public Dictionary<Guid, List<string>> ProjektVersionen { get; set; } = new();

    public static string ProjektSchluessel(Guid id) => "projekt:" + id.ToString("N");

    public int ProjektVersionAnlegen(Guid id, string code)
    {
        if (!EigeneProjekte.ContainsKey(id)) throw new ArgumentException("Unbekanntes Projekt.", nameof(id));

        string schluessel = ProjektSchluessel(id);
        string bisher = Code.GetValueOrDefault(schluessel, "");
        if (!ProjektVersionen.TryGetValue(id, out var versionen) || versionen.Count == 0)
        {
            versionen = new List<string> { bisher };
            ProjektVersionen[id] = versionen;
        }
        else if (bisher != code && bisher != versionen[^1])
        {
            versionen.Add(bisher);
        }
        versionen.Add(code);
        Code[schluessel] = code;
        return versionen.Count;
    }
    public void ProjektLoeschen(Guid id)
    {
        EigeneProjekte.Remove(id);
        ProjektVersionen.Remove(id);
        Code.Remove(ProjektSchluessel(id));
    }

    public void ProjektVersionLoeschen(Guid id, int version)
    {
        if (ProjektVersionen.TryGetValue(id, out var versionen) && version > 0 && version <= versionen.Count)
            versionen[version - 1] = null; // Freie Plätze erhalten die Nummern der übrigen Versionen.
    }

    /// <summary>Erledigte freie Aufgaben (Reiter „Freie Aufgaben“). Getrennt von <see cref="GeloesteAufgaben"/>,
    /// damit Lektionsfortschritt und Erfolge unverändert bleiben. Erledigt bleibt erledigt, auch beim Wiederholen.</summary>
    public HashSet<string> ErledigteFreieAufgaben { get; set; } = new();
    public Dictionary<string, List<Aufgabe>> ImportierteAufgaben { get; set; } = new();
    /// <summary>Zuletzt geöffnete freie Aufgabe – beim nächsten Öffnen des Reiters geht es dort weiter.</summary>
    public string LetzteFreieAufgabe { get; set; }

    /// <summary>Erledigte Aufgaben im Reiter „Prüfungsvorbereitung“ (getrennt von Lektionen und freien Aufgaben).</summary>
    public HashSet<string> ErledigtePruefungsaufgaben { get; set; } = new();
    /// <summary>Zuletzt geöffnete Aufgabe der Prüfungsvorbereitung.</summary>
    public string LetztePruefungsaufgabe { get; set; }

    /// <summary>Beste Anzahl richtiger Quiz-Antworten je Lektion.</summary>
    public Dictionary<string, int> QuizPunkte { get; set; } = new();
    public HashSet<string> GeleseneLektionen { get; set; } = new();
    public string LetzteLektion { get; set; }
    public int Ausfuehrungen { get; set; }
    public int ErfolgreicheLaeufe { get; set; }
    public int SpielwieseLaeufe { get; set; }
    public bool FehlerBehoben { get; set; }
    public bool EndlosschleifeGestoppt { get; set; }
    public bool AllesFreigeschaltet { get; set; }
    public double Schriftgroesse { get; set; } = 15;
    public int Zeitlimit { get; set; } = 10;
    public string Design { get; set; } = "matrix";
    public bool ExternesTerminal { get; set; }
    public bool MatrixRegen { get; set; } = true;
    public bool MatrixRegenSilber { get; set; }
    public bool MatrixRegenGold { get; set; }

    public bool MatrixRegenAktiv() => Design switch
    {
        "silber" => MatrixRegenSilber,
        "gold" => MatrixRegenGold,
        _ => MatrixRegen,
    };

    public void MatrixRegenSetzen(bool an)
    {
        switch (Design)
        {
            case "silber": MatrixRegenSilber = an; break;
            case "gold": MatrixRegenGold = an; break;
            default: MatrixRegen = an; break;
        }
    }

    public double MatrixStufe { get; set; } = 0.7;
    public double MatrixTempo { get; set; } = 1.0;
    public bool Autovervollstaendigung { get; set; } = true;
    /// <summary>Beim Start still auf GitHub nach einer neuen Version suchen.</summary>
    public bool UpdateBeimStart { get; set; } = true;
    /// <summary>„Diese Version überspringen“: diese Version wird beim Start nicht mehr angeboten.</summary>
    public string UpdateUebersprungen { get; set; }
    public DateTime ErsterStart { get; set; } = DateTime.Now;

    /// <summary>Lokaler App-Ordner (%AppData%\CSharpLernen): Einstellungen, Zeiger-Datei, fehler.log, eigene Lektionen.
    /// Der Name bleibt bewusst „CSharpLernen“ (alter App-Name), damit gespeicherter Fortschritt erhalten bleibt.</summary>
    public static string Ordner => Speicherort.StandardOrdner;
    /// <summary>Ordner des Lernstands (Standard oder z. B. OneDrive\SharpLab). Wird von <see cref="Laden"/> gesetzt.</summary>
    public static string LernstandOrdner { get; set; }
    public static string Datei => Speicherort.LernstandDatei(LernstandOrdner ?? Ordner);
    public static string EinstellungenDatei => Path.Combine(Ordner, "einstellungen.json");
    /// <summary>Meldung für den Start, z. B. wenn der gewählte Ordner nicht erreichbar war (dann gilt der Standard).</summary>
    internal static bool GlobalVerwaltet { get; private set; }
    public static string StartHinweis { get; set; }
    /// <summary>Wird einmal je Sitzung ausgelöst, wenn der Lernstand nicht gespeichert werden konnte.</summary>
    public static event Action<Exception> Speicherfehler;
    static bool speicherfehlerGemeldet;

    /// <summary>Diese Werte bleiben auf jedem Rechner lokal (einstellungen.json), nur der Rest wandert mit dem Lernstand.</summary>
    public static readonly string[] EinstellungsFelder =
        { nameof(Schriftgroesse), nameof(Zeitlimit), nameof(Design), nameof(ExternesTerminal), nameof(MatrixRegen), nameof(MatrixRegenSilber), nameof(MatrixRegenGold), nameof(MatrixStufe), nameof(MatrixTempo), nameof(Autovervollstaendigung), nameof(AllesFreigeschaltet),
          nameof(UpdateBeimStart), nameof(UpdateUebersprungen) };

    static readonly JsonSerializerOptions Optionen = new() { WriteIndented = true };

    public static void Protokoll(Exception ex, string quelle) =>
        CSharpLernen.Engine.FehlerProtokoll.Schreiben(Path.Combine(Ordner, "fehler.log"), ex, quelle);

    /// <summary>Lädt Einstellungen (lokal) und Lernstand (Standard oder gewählter Ordner). Ist der gewählte Ordner
    /// nicht erreichbar, gilt wieder der Standard und <see cref="StartHinweis"/> erklärt das.</summary>
    public static Fortschritt Laden()
    {
        StartHinweis = null;
        string basis = Speicherort.LeseBasis();
        string ordner = Speicherort.LernstandOrdner(basis);
        string lokal = Speicherort.LernstandDatei(Speicherort.StandardOrdner);
        string bisher = Speicherort.LernstandDatei(ordner);
        string vorher = null;
        try
        {
            var merkdatei = Path.Combine(Ordner, "dev-suite-lernstand.txt");
            if (File.Exists(merkdatei)) vorher = File.ReadAllText(merkdatei);
        }
        catch (Exception ex) { Protokoll(ex, "Bisherigen Lernstand ermitteln"); }
        var startort = GlobalerLernstand.Ermitteln(Speicherort.Unterordner, bisher, lokal);
        GlobalVerwaltet = startort.Global;
        if (GlobalVerwaltet)
        {
            ordner = Path.GetDirectoryName(startort.Datei);
            StartHinweis = startort.Hinweis;
        }
        else if (basis != null && !Speicherort.IstBeschreibbar(ordner, out var fehler))
        {
            Protokoll(new IOException($"Lernstand-Ordner nicht erreichbar: {ordner} – {fehler}"), "Speicherort beim Start");
            StartHinweis = $"Der Ordner für deinen Lernstand ist gerade nicht erreichbar:\n{ordner}\n\nSharpLab benutzt deshalb wieder den Standard-Ordner. In den Einstellungen kannst du den Ordner neu wählen.";
            try { Speicherort.SchreibeBasis(null); } catch { }
            ordner = Speicherort.StandardOrdner;
        }
        LernstandOrdner = ordner;

        Fortschritt f = LadeDatei(Datei);
        // Nur einen lesbaren oder noch nicht existierenden Zielstand zusammenführen.
        // Ein beschädigter Zielstand darf nicht durch die Wiederherstellung ersetzt werden.
        if (GlobalVerwaltet && !Speicherort.IstStandard(ordner) && (f != null || !File.Exists(Datei)))
        {
            try
            {
                var quellen = new List<string> { lokal, bisher, vorher };
                var oneDrive = Speicherort.OneDriveOrdner();
                if (oneDrive != null)
                {
                    var relativ = Path.GetRelativePath(oneDrive, ordner);
                    if (!Path.IsPathRooted(relativ) && relativ != ".." &&
                        !relativ.StartsWith(".." + Path.DirectorySeparatorChar, StringComparison.Ordinal))
                        quellen.Add(Speicherort.LernstandDatei(Speicherort.LernstandOrdner(oneDrive)));
                }
                if (Directory.Exists(Ordner))
                    quellen.AddRange(Directory.GetFiles(Ordner, "fortschritt.notfall-*.json"));
                var wiederhergestellt = Wiederherstellen(Datei, f ?? new Fortschritt(), quellen, Ordner);
                if (wiederhergestellt != null)
                {
                    f = wiederhergestellt;
                    StartHinweis = "Vorhandene Lernstände wurden zusammengeführt. Sicherungen liegen im lokalen CSharpLernen-Ordner unter Lernstand-Sicherungen.";
                }
            }
            catch (Exception ex)
            {
                Protokoll(ex, "Lernstand wiederherstellen");
                StartHinweis = "Der zusätzliche Lernstand konnte nicht zusammengeführt werden. Die Quelldateien bleiben erhalten; beim nächsten Start wird es erneut versucht.";
            }
        }
        f ??= new Fortschritt();
        // Einstellungen: einstellungen.json; ältere Versionen hatten alles zusammen in der lokalen fortschritt.json.
        Fortschritt e = LadeDatei(EinstellungenDatei) ?? LadeDatei(Speicherort.LernstandDatei(Ordner));
        if (e != null) f.UebernimmEinstellungen(e);
        f.Bereinigen();
        return f;
    }

    /// <summary>Liest eine Datei; bei kaputtem Inhalt wird eine Kopie „.kaputt“ abgelegt und null geliefert.</summary>
    public static Fortschritt LadeDatei(string datei)
    {
        try
        {
            if (File.Exists(datei)) return AusJson(File.ReadAllText(datei));
        }
        catch (Exception ex)
        {
            Protokoll(ex, "Laden " + datei);
            try { File.Copy(datei, datei + ".kaputt", true); } catch { }
        }
        return null;
    }

    public void UebernimmEinstellungen(Fortschritt q)
    {
        foreach (var name in EinstellungsFelder)
        {
            var p = typeof(Fortschritt).GetProperty(name);
            p.SetValue(this, p.GetValue(q));
        }
    }

    /// <summary>Übernimmt alles außer den lokalen Einstellungen (z. B. nach „Diesen übernehmen“).</summary>
    public void UebernimmLernstand(Fortschritt q)
    {
        foreach (var p in typeof(Fortschritt).GetProperties().Where(p => p.CanRead && p.CanWrite && p.GetIndexParameters().Length == 0 && !EinstellungsFelder.Contains(p.Name)))
            p.SetValue(this, p.GetValue(q));
        Bereinigen();
    }

    /// <summary>JSON des Lernstands (ohne lokale Einstellungen).</summary>
    public string LernstandJson()
    {
        var obj = JsonSerializer.SerializeToNode(this, Optionen).AsObject();
        foreach (var name in EinstellungsFelder) obj.Remove(name);
        return obj.ToJsonString(Optionen);
    }

    /// <summary>JSON nur der lokalen Einstellungen.</summary>
    public string EinstellungenJson()
    {
        var alles = JsonSerializer.SerializeToNode(this, Optionen).AsObject();
        var obj = new JsonObject();
        foreach (var name in EinstellungsFelder) obj[name] = alles[name]?.DeepClone();
        return obj.ToJsonString(Optionen);
    }

    /// <summary>Liest gespeicherten Fortschritt und bereinigt ihn (alte Dateien können leere oder fehlende Werte enthalten).</summary>
    public static Fortschritt AusJson(string json)
    {
        var f = JsonSerializer.Deserialize<Fortschritt>(json) ?? new Fortschritt();
        f.Bereinigen();
        return f;
    }

    /// <summary>Ersetzt null, leere oder unsinnige Werte durch Standardwerte, damit nichts davon die Oberfläche stört.</summary>
    public void Bereinigen()
    {
        GeloesteAufgaben = Ohne(GeloesteAufgaben);
        GeleseneLektionen = Ohne(GeleseneLektionen);
        ErledigteFreieAufgaben = Ohne(ErledigteFreieAufgaben);
        ImportierteAufgaben = ImportierteAufgaben == null ? new() : ImportierteAufgaben
            .Where(kv => kv.Value != null)
            .ToDictionary(kv => kv.Key, kv => kv.Value.Where(a => a != null).ToList());
        if (string.IsNullOrWhiteSpace(LetzteFreieAufgabe)) LetzteFreieAufgabe = null;
        ErledigtePruefungsaufgaben = Ohne(ErledigtePruefungsaufgaben);
        if (string.IsNullOrWhiteSpace(LetztePruefungsaufgabe)) LetztePruefungsaufgabe = null;
        Code = Code == null ? new() : Code.Where(kv => !string.IsNullOrWhiteSpace(kv.Key) && kv.Value != null).ToDictionary(kv => kv.Key, kv => kv.Value);
        EigeneProjekte = EigeneProjekte == null ? new() : EigeneProjekte
            .Where(kv => kv.Key != Guid.Empty && !string.IsNullOrWhiteSpace(kv.Value))
            .ToDictionary(kv => kv.Key, kv => kv.Value.Trim());
        ProjektVersionen = ProjektVersionen == null ? new() : ProjektVersionen
            .Where(kv => EigeneProjekte.ContainsKey(kv.Key) && kv.Value != null)
            .ToDictionary(kv => kv.Key, kv => kv.Value);
        QuizPunkte = QuizPunkte == null ? new() : QuizPunkte.Where(kv => !string.IsNullOrWhiteSpace(kv.Key)).ToDictionary(kv => kv.Key, kv => Math.Max(0, kv.Value));
        if (string.IsNullOrWhiteSpace(LetzteLektion)) LetzteLektion = null;
        Schriftgroesse = Zahl(Schriftgroesse, 10, 30, 15);
        Zeitlimit = Zeitlimit < 3 || Zeitlimit > 60 ? 10 : Zeitlimit;
        if (Design is not ("matrix" or "silber" or "gold")) Design = "matrix";
        MatrixStufe = Zahl(MatrixStufe, 0, 1, 0.7);
        MatrixTempo = Zahl(MatrixTempo, 0.3, 2.5, 1.0);
        if (ErsterStart == default || ErsterStart > DateTime.Now.AddDays(1)) ErsterStart = DateTime.Now;
        Ausfuehrungen = Math.Max(0, Ausfuehrungen);
        ErfolgreicheLaeufe = Math.Max(0, ErfolgreicheLaeufe);
        SpielwieseLaeufe = Math.Max(0, SpielwieseLaeufe);
    }

    static HashSet<string> Ohne(HashSet<string> menge) =>
        menge == null ? new() : new HashSet<string>(menge.Where(s => !string.IsNullOrWhiteSpace(s)));

    /// <summary>Außerhalb des Bereichs oder NaN → Standardwert (bewusst nicht geklemmt: ein kaputter Wert soll nicht am Rand kleben).</summary>
    static double Zahl(double wert, double min, double max, double standard) =>
        double.IsNaN(wert) || double.IsInfinity(wert) || wert < min || wert > max ? standard : wert;

    // Einmalige, inhaltsbasierte Wiederherstellung pro Quell- und Zielpfad.
    // Unveränderte Altdateien werden nicht bei jedem Start erneut eingespielt
    // (insbesondere nicht nach einem bewussten Zurücksetzen).
    static string Fingerabdruck(string text) => Convert.ToHexString(
        System.Security.Cryptography.SHA256.HashData(System.Text.Encoding.UTF8.GetBytes(text)));

    static void Sicherung(string ordner, string json)
    {
        var datei = Path.Combine(ordner, "Lernstand-Sicherungen", Fingerabdruck(json) + ".json");
        if (!File.Exists(datei)) Speicherort.AtomarSchreiben(datei, json);
    }

    internal static Fortschritt Wiederherstellen(string ziel, Fortschritt stand,
        IEnumerable<string> quellen, string lokalordner)
    {
        var zusammen = AusJson(stand.LernstandJson());
        var quittungen = new List<(string Datei, string Hash)>();
        foreach (var quelle in quellen.Where(q => !string.IsNullOrWhiteSpace(q))
            .Distinct(StringComparer.OrdinalIgnoreCase))
        {
            if (!Path.IsPathFullyQualified(quelle) || Speicherort.IstGleich(quelle, ziel)) continue;
            string json;
            try { json = File.ReadAllText(quelle); }
            catch (FileNotFoundException) { continue; }
            catch (DirectoryNotFoundException) { continue; }
            var hash = Fingerabdruck(json);
            var schluessel = Fingerabdruck(Path.GetFullPath(ziel).ToUpperInvariant() + "\\n" +
                Path.GetFullPath(quelle).ToUpperInvariant());
            var quittung = Path.Combine(lokalordner, "Lernstand-Sicherungen", schluessel + ".importiert");
            if (File.Exists(quittung) && File.ReadAllText(quittung) == hash) continue;
            Fortschritt anderer;
            try
            {
                using var dokument = JsonDocument.Parse(json);
                if (dokument.RootElement.ValueKind != JsonValueKind.Object) continue;
                anderer = AusJson(json);
            }
            catch (JsonException ex) { Protokoll(ex, "Alten Lernstand lesen " + quelle); continue; }
            Sicherung(lokalordner, json);
            zusammen.ErgaenzeLernstand(anderer);
            quittungen.Add((quittung, hash));
        }
        if (quittungen.Count == 0) return null;
        // Beide Originale sichern, bevor der Zielstand verändert wird.
        if (File.Exists(ziel)) Sicherung(lokalordner, File.ReadAllText(ziel));
        if (zusammen.LernstandJson() != stand.LernstandJson() || !File.Exists(ziel))
            Speicherort.AtomarSchreiben(ziel, zusammen.LernstandJson());
        // Erst nach erfolgreichem Schreiben quittieren. Ein Abbruch davor ist wiederholbar.
        foreach (var (datei, hash) in quittungen)
            Speicherort.AtomarSchreiben(datei, hash);
        return zusammen;
    }

    internal void ErgaenzeLernstand(Fortschritt quelle)
    {
        GeloesteAufgaben.UnionWith(quelle.GeloesteAufgaben);
        GeleseneLektionen.UnionWith(quelle.GeleseneLektionen);
        ErledigteFreieAufgaben.UnionWith(quelle.ErledigteFreieAufgaben);
        ErledigtePruefungsaufgaben.UnionWith(quelle.ErledigtePruefungsaufgaben);
        foreach (var (id, punkte) in quelle.QuizPunkte)
            QuizPunkte[id] = Math.Max(QuizPunkte.GetValueOrDefault(id), punkte);
        // Bei zwei verschiedenen Lösungen bleibt der Zielcode aktiv. Der andere
        // Code ist vollständig in der gesicherten Quelldatei erhalten.
        foreach (var (id, code) in quelle.Code) Code.TryAdd(id, code);
        foreach (var (id, titel) in quelle.EigeneProjekte) EigeneProjekte.TryAdd(id, titel);
        foreach (var (id, versionen) in quelle.ProjektVersionen) ProjektVersionen.TryAdd(id, versionen);
        foreach (var (stufe, aufgaben) in quelle.ImportierteAufgaben)
        {
            if (!ImportierteAufgaben.TryGetValue(stufe, out var ziel))
                ImportierteAufgaben[stufe] = ziel = new();
            foreach (var aufgabe in aufgaben)
                if (!ziel.Any(a => a.Id == aufgabe.Id)) ziel.Add(aufgabe);
        }
        LetzteLektion ??= quelle.LetzteLektion;
        LetzteFreieAufgabe ??= quelle.LetzteFreieAufgabe;
        LetztePruefungsaufgabe ??= quelle.LetztePruefungsaufgabe;
        Ausfuehrungen = Math.Max(Ausfuehrungen, quelle.Ausfuehrungen);
        ErfolgreicheLaeufe = Math.Max(ErfolgreicheLaeufe, quelle.ErfolgreicheLaeufe);
        SpielwieseLaeufe = Math.Max(SpielwieseLaeufe, quelle.SpielwieseLaeufe);
        FehlerBehoben |= quelle.FehlerBehoben;
        EndlosschleifeGestoppt |= quelle.EndlosschleifeGestoppt;
        if (quelle.ErsterStart < ErsterStart) ErsterStart = quelle.ErsterStart;
    }

    internal void SpeichereLernstand() => Speicherort.AtomarSchreiben(Datei, LernstandJson());

    /// <summary>Speichert Einstellungen lokal und den Lernstand am gewählten Ort – beides atomar (Temp-Datei + Replace).</summary>
    public void Speichern()
    {
        try { Speicherort.AtomarSchreiben(EinstellungenDatei, EinstellungenJson()); }
        catch (Exception ex) { Protokoll(ex, "Einstellungen speichern"); }
        try
        {
            SpeichereLernstand();
        }
        catch (Exception ex)
        {
            Protokoll(ex, "Lernstand speichern");
            // Ein Schreibfehler im Cloudordner darf nicht den letzten Arbeitsstand kosten.
            // Inhaltlich identische Notfallstände werden nur einmal gespeichert.
            if (!Speicherort.IstStandard(LernstandOrdner ?? Ordner))
            {
                try
                {
                    string json = LernstandJson();
                    Speicherort.AtomarSchreiben(Path.Combine(Ordner,
                        "fortschritt.notfall-" + Fingerabdruck(json) + ".json"), json);
                }
                catch (Exception lokalFehler) { Protokoll(lokalFehler, "Notfall-Lernstand speichern"); }
            }
            if (!speicherfehlerGemeldet) { speicherfehlerGemeldet = true; try { Speicherfehler?.Invoke(ex); } catch { } }
        }
    }
}
