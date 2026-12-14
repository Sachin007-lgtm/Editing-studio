// Windows shim: lets programs that spawn "gcloud" without a shell (Node spawnSync) reach gcloud.cmd.
// Only put tools/bin on PATH for cloud-render commands (tools/cloud_render.py does this).
using System; using System.Diagnostics; using System.Text;
class P { static int Main(string[] a) {
  var sb = new StringBuilder();
  foreach (var s in a) { sb.Append(' '); sb.Append('"').Append(s.Replace("\"", "\\\"")).Append('"'); }
  var cmd = Environment.GetEnvironmentVariable("GCLOUD_CMD");
  if (string.IsNullOrEmpty(cmd)) cmd = Environment.ExpandEnvironmentVariables(@"%LOCALAPPDATA%\Google\Cloud SDK\google-cloud-sdk\bin\gcloud.cmd");
  var psi = new ProcessStartInfo("cmd.exe", "/d /s /c \"\"" + cmd + "\"" + sb + "\"") { UseShellExecute = false };
  var p = Process.Start(psi); p.WaitForExit(); return p.ExitCode; } }
