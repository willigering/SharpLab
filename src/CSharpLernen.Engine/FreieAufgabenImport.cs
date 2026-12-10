using System.Text.RegularExpressions;

namespace CSharpLernen.Engine;

public static class FreieAufgabenImport
{
    public const int MaximaleDateigroesse = 1024 * 1024;

    /// <summary>Prüft das ganze Paket, bevor neue Aufgaben zum Lernstand hinzugefügt werden.</summary>
    public static FreieAufgabenKatalog Lesen(string json, IEnumerable<string> stufenIds)
    {
        if (json.Length > MaximaleDateigroesse)
            throw new InvalidDataException("Die Aufgabendatei darf höchstens 1 MB groß sein.");

        var paket = FreieAufgabenLader.AusJson(json);
        if (paket.Stufen is not { Count: > 0 })
            throw new InvalidDataException("Die Aufgabendatei braucht eine Liste „levels“ mit mindestens einer Schwierigkeit.");

        var erlaubteStufen = stufenIds.ToHashSet(StringComparer.Ordinal);
        var ids = new HashSet<string>(StringComparer.Ordinal);
        foreach (var stufe in paket.Stufen)
        {
            if (stufe?.Id == null || !erlaubteStufen.Contains(stufe.Id))
                throw new InvalidDataException("Gültige Stufen-IDs sind leicht, mittel und schwer.");
            if (stufe.Aufgaben is not { Count: > 0 })
                throw new InvalidDataException($"In „{stufe.Id}“ fehlt die Liste „exercises“ mit den Aufgaben.");

            foreach (var aufgabe in stufe.Aufgaben)
            {
                if (aufgabe?.Id == null || !Regex.IsMatch(aufgabe.Id, @"\Aimport-[a-z0-9][a-z0-9-]{0,79}\z"))
                    throw new InvalidDataException("Jede Aufgaben-ID muss mit „import-“ anfangen und darf nur Kleinbuchstaben (a–z), Ziffern und Bindestriche enthalten.");
                if (!ids.Add(aufgabe.Id))
                    throw new InvalidDataException($"Die ID „{aufgabe.Id}“ steht mehrmals in der Datei.");
                if (string.IsNullOrWhiteSpace(aufgabe.Titel) || string.IsNullOrWhiteSpace(aufgabe.Aufgabentext))
                    throw new InvalidDataException($"Bei „{aufgabe.Id}“ fehlen Titel oder Aufgabenstellung.");
                if (aufgabe.Startcode == null || aufgabe.Loesung == null || aufgabe.Tipp == null || aufgabe.Thema == null)
                    throw new InvalidDataException($"Bei „{aufgabe.Id}“ müssen Startcode, Lösung, Tipp und Thema Text sein.");
                if (aufgabe.Vergleich is not ("exact" or "lenient"))
                    throw new InvalidDataException($"Bei „{aufgabe.Id}“ muss „compare“ entweder „exact“ oder „lenient“ sein.");
                if (aufgabe.Tests is not { Count: >= 1 and <= 10 }
                    || aufgabe.Tests.Any(t => t?.Erwartet == null || t.Eingabe == null || t.Eingabe.Any(e => e == null)))
                    throw new InvalidDataException($"„{aufgabe.Id}“ braucht 1 bis 10 gültige Tests mit Eingaben und erwarteter Ausgabe.");

                if (aufgabe.Anforderungen == null || aufgabe.Anforderungen.Any(a => a?.Muster == null || a.Meldung == null))
                    throw new InvalidDataException($"„{aufgabe.Id}“ enthält ungültige Code-Hinweise.");
                foreach (var anforderung in aufgabe.Anforderungen)
                {
                    try { _ = new Regex(anforderung.Muster); }
                    catch (ArgumentException ex)
                    {
                        throw new InvalidDataException($"„{aufgabe.Id}“ enthält einen ungültigen regulären Ausdruck.", ex);
                    }
                }
            }
        }
        return paket;
    }
}
