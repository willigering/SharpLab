using System.Text.RegularExpressions;
using System.Windows;
using System.Windows.Automation;
using System.Windows.Controls;
using CSharpLernen.Engine;

namespace CSharpLernen;

public partial class MainWindow
{
    static readonly Regex FehltMeldung = new(@"^Es fehlt (die|der|das) (Methode|Klasse) (`[^`]+`)\.?$", RegexOptions.Compiled);

    /// <summary>Pflichtzeilen als Kriterium: „Es fehlt die Methode `X`.“ wird zu „Der Code enthält die Methode `X`.“</summary>
    static string AlsKriterium(string meldung)
    {
        var m = FehltMeldung.Match(meldung.Trim());
        return m.Success ? $"Der Code enthält {(m.Groups[1].Value == "die" ? "die" : m.Groups[1].Value)} {m.Groups[2].Value} {m.Groups[3].Value}." : meldung;
    }

    /// <summary>„Deine Aufgabe“, „Beispiele“ und „Das wird geprüft“ als eigene, gut auffindbare Blöcke.</summary>
    void AufgabeAnsichtBauen(Panel host, Aufgabe a, bool nurPruefung = false)
    {
        var ansicht = AufgabenAnsicht.Bauen(a);
        if (!ansicht.Gegliedert)
        {
            if (!nurPruefung) Ui.Markdown(host, ansicht.Auftrag, null);
            return;
        }

        if (!nurPruefung)
        {
            var auftrag = new StackPanel();
            auftrag.Children.Add(Ui.Text("Deine Aufgabe", 13, "Akzent", FontWeights.Bold, new Thickness(0, 0, 0, 6)));
            Ui.Markdown(auftrag, ansicht.Auftrag, null);
            host.Children.Add(Block(auftrag, "Akzent", "DeineAufgabe", "Deine Aufgabe"));

            if (ansicht.Beispiele.Count > 0)
            {
                var bsp = new StackPanel();
                bsp.Children.Add(Ui.Text("Beispiele", 13, "TextHell", FontWeights.Bold, new Thickness(0, 0, 0, 6)));
                bsp.Children.Add(Ui.Text(ansicht.Beispiele.Any(b => b.Eingabe.Length > 0)
                    ? "So soll sich dein Programm verhalten. Probiere es danach mit F5 aus."
                    : "So soll die Ausgabe aussehen.", 11.5, "TextGedimmt", rand: new Thickness(0, 0, 0, 6)));
                foreach (var b in ansicht.Beispiele)
                {
                    var gitter = new Grid { Margin = new Thickness(0, 0, 0, 8) };
                    if (b.Eingabe.Length > 0)
                    {
                        gitter.ColumnDefinitions.Add(new ColumnDefinition { Width = new GridLength(1, GridUnitType.Star), MinWidth = 80 });
                        gitter.ColumnDefinitions.Add(new ColumnDefinition { Width = new GridLength(10) });
                        gitter.ColumnDefinitions.Add(new ColumnDefinition { Width = new GridLength(2, GridUnitType.Star), MinWidth = 120 });
                        gitter.Children.Add(AusgabeSpalte("Eingabe", b.Eingabe));
                        var rechts = AusgabeSpalte("Ausgabe", b.Ausgabe);
                        Grid.SetColumn(rechts, 2);
                        gitter.Children.Add(rechts);
                    }
                    else gitter.Children.Add(AusgabeSpalte("Ausgabe", b.Ausgabe));
                    bsp.Children.Add(gitter);
                }
                host.Children.Add(Block(bsp, "Rand", "Beispiele", "Beispiele"));
            }
        }

        var pruef = new StackPanel();
        pruef.Children.Add(Ui.Text("Das wird geprüft", 13, "TextHell", FontWeights.Bold, new Thickness(0, 0, 0, 6)));
        foreach (var z in ansicht.Pflicht) pruef.Children.Add(Ui.Text("✓  " + AlsKriterium(z), 12.5, "TextMittel", rand: new Thickness(0, 0, 0, 3)));
        if (ansicht.Empfehlungen.Count > 0)
        {
            pruef.Children.Add(Ui.Text("Empfohlen, aber keine Pflicht:", 11.5, "TextGedimmt", FontWeights.SemiBold, new Thickness(0, 6, 0, 2)));
            foreach (var z in ansicht.Empfehlungen) pruef.Children.Add(Ui.Text("•  " + z, 12, "TextGedimmt", rand: new Thickness(0, 0, 0, 2)));
        }
        pruef.Children.Add(Ui.Text(ansicht.Varianten, 11.5, "TextGedimmt", rand: new Thickness(0, 6, 0, 0)));
        host.Children.Add(Block(pruef, "Rand", "DasWirdGeprueft", "Das wird geprüft"));
    }

    static Border Block(UIElement inhalt, string randFarbe, string automationId, string name)
    {
        var rahmen = new Border
        {
            BorderBrush = Ui.B(randFarbe),
            BorderThickness = new Thickness(randFarbe == "Akzent" ? 3 : 1, 0, 0, 0),
            Padding = new Thickness(14, 10, 14, 10),
            Margin = new Thickness(0, 0, 0, 12),
            Child = inhalt,
        };
        rahmen.SetResourceReference(Border.BackgroundProperty, "EingabeHinweis");
        AutomationProperties.SetAutomationId(rahmen, automationId);
        AutomationProperties.SetName(rahmen, name);
        return rahmen;
    }

    /// <summary>Tipp und Musterlösung stehen in eigenen Bereichen, die man ein- und ausklappen kann.</summary>
    static Expander Einklappbar(string titel, StackPanel inhalt)
    {
        var e = new Expander
        {
            Header = Ui.Text(titel, 13.5, "TextHell", FontWeights.SemiBold),
            Content = inhalt,
            Foreground = Ui.B("TextMittel"),
            IsExpanded = false,
            Visibility = Visibility.Collapsed,
            Margin = new Thickness(0, 0, 0, 8),
        };
        AutomationProperties.SetName(e, titel);
        return e;
    }

    /// <summary>Zeigt den Bereich zum ersten Mal aufgeklappt, danach klappt jeder Aufruf ihn zu oder auf.</summary>
    static void Umschalten(Expander e)
    {
        if (e.Visibility != Visibility.Visible) { e.Visibility = Visibility.Visible; e.IsExpanded = true; }
        else e.IsExpanded = !e.IsExpanded;
    }

    /// <summary>Ausgabetests und Lernziel getrennt benennen, danach die Eingabe des ersten gescheiterten Tests.</summary>
    static void PruefDetailsAnhaengen(StackPanel sp, Pruefergebnis r)
    {
        if (r.Lauf?.Ausgang == Ausgang.Kompilierfehler) return;
        if (r.AusgabeBestanden && !r.LernzielErfuellt)
        {
            sp.Children.Add(Ui.Text("Ausgabetests: bestanden", 12, "Gruen", FontWeights.SemiBold, new Thickness(0, 8, 0, 0)));
            sp.Children.Add(Ui.Text("Lernziel: noch nicht erfüllt", 12, "Gelb", FontWeights.SemiBold, new Thickness(0, 2, 0, 0)));
        }
        if (!r.Bestanden && r.Eingabe is { Count: > 0 })
        {
            var eingabe = AusgabeSpalte("Eingabe beim gescheiterten Test", string.Join("\n", r.Eingabe.Select(e => e.Length == 0 ? "(leere Zeile)" : e)));
            eingabe.Margin = new Thickness(0, 10, 0, 0);
            sp.Children.Add(eingabe);
        }
    }
}
