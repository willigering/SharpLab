using System.Text;

namespace CSharpLernen.Engine;

/// <summary>Erzeugt einen sichtbaren, nicht ausführbaren Aufgabenkommentar für den Lernpfad.</summary>
public static class AufgabenKommentar
{
    const string Anfang = "// === C#Lab: Aufgabenstellung ===";
    const string Ende = "// === C#Lab: Ende Aufgabenstellung ===";

    public static string MitKopf(Aufgabe aufgabe, string code)
    {
        var ansicht = AufgabenAnsicht.Bauen(aufgabe);
        var text = new StringBuilder();
        text.Append(Anfang).Append('\n');

        void Zeilen(string inhalt, bool umbrechen = false)
        {
            foreach (string original in inhalt.Replace("\r\n", "\n").Replace('\r', '\n')
                .Replace('\u0085', '\n').Replace('\u2028', '\n').Replace('\u2029', '\n').Split('\n'))
            {
                string zeile = original;
                while (umbrechen && zeile.Length > 90)
                {
                    int trennstelle = zeile.LastIndexOf(' ', 90);
                    if (trennstelle <= 0) break;
                    text.Append("// ").Append(zeile[..trennstelle]).Append('\n');
                    zeile = zeile[(trennstelle + 1)..].TrimStart();
                }
                text.Append("//").Append(zeile.Length == 0 ? "" : " " + zeile).Append('\n');
            }
        }

        Zeilen(aufgabe.Titel);
        Zeilen("");
        Zeilen(ansicht.Auftrag, umbrechen: true);
        for (int i = 0; i < ansicht.Beispiele.Count; i++)
        {
            var beispiel = ansicht.Beispiele[i];
            Zeilen("");
            string nummer = ansicht.Beispiele.Count > 1 ? $" (Beispiel {i + 1})" : "";
            if (beispiel.Eingabe.Length > 0)
            {
                Zeilen("Eingabe" + nummer + ":");
                Zeilen(beispiel.Eingabe);
            }
            Zeilen("Erwartete Ausgabe" + nummer + ":");
            Zeilen(beispiel.Ausgabe);
        }
        Zeilen("");
        Zeilen("Schreibe deinen Code unter diesen Kommentar. F5 = Ausführen, F6 = Prüfen.");
        text.Append(Ende).Append("\n\n");
        return text.Append(OhneKopf(code)).ToString();
    }

    /// <summary>Entfernt nur den markierten, führenden C#Lab-Kopf; eigene Kommentare bleiben erhalten.</summary>
    public static string OhneKopf(string code)
    {
        int erste = code.IndexOf('\n');
        if (erste < 0 || code[..erste].TrimEnd('\r') != Anfang) return code;
        int position = erste + 1;
        while (position < code.Length)
        {
            int naechste = code.IndexOf('\n', position);
            int ende = naechste < 0 ? code.Length : naechste;
            string zeile = code[position..ende].TrimEnd('\r');
            if (zeile == Ende)
            {
                int start = naechste < 0 ? code.Length : naechste + 1;
                if (code.AsSpan(start).StartsWith("\r\n")) start += 2;
                else if (start < code.Length && code[start] == '\n') start++;
                return code[start..];
            }
            // Bei einem unvollständigen oder manuell entfernten Kopf niemals Nutzercode abschneiden.
            if (!zeile.StartsWith("//", StringComparison.Ordinal) || naechste < 0) return code;
            position = naechste + 1;
        }
        return code;
    }
}
