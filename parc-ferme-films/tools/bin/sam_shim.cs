// Windows shim: lets programs that spawn "sam" without a shell (Node spawnSync) reach AWS SAM CLI cleanly.
// Calls SAM's bundled python.exe -m samcli directly so cmd.exe never mangles quotes or '=' arguments.
using System;
using System.Diagnostics;
using System.Text;

class P {
  static string Quote(string s) {
    if (string.IsNullOrEmpty(s)) return "\"\"";
    if (s.IndexOfAny(new[] { ' ', '\t', '\n', '\v', '"' }) < 0) return s;
    var sb = new StringBuilder("\"");
    int bs = 0;
    foreach (char c in s) {
      if (c == '\\') { bs++; }
      else if (c == '"') { sb.Append('\\', bs * 2 + 1).Append('"'); bs = 0; }
      else { sb.Append('\\', bs).Append(c); bs = 0; }
    }
    sb.Append('\\', bs * 2).Append('"');
    return sb.ToString();
  }

  static int Main(string[] a) {
    var py = Environment.GetEnvironmentVariable("SAM_PYTHON");
    if (string.IsNullOrEmpty(py)) py = @"C:\Program Files\Amazon\AWSSAMCLI\runtime\python.exe";
    var sb = new StringBuilder("-m samcli");
    foreach (var s in a) sb.Append(' ').Append(Quote(s));
    var psi = new ProcessStartInfo(py, sb.ToString()) { UseShellExecute = false };
    var p = Process.Start(psi);
    p.WaitForExit();
    return p.ExitCode;
  }
}
