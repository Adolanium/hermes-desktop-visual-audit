import Cocoa
import ApplicationServices
let app=NSRunningApplication.runningApplications(withBundleIdentifier:"com.nousresearch.hermes").first!
let el=AXUIElementCreateApplication(app.processIdentifier)
func v(_ x:AXUIElement,_ k:String)->CFTypeRef? {var a:CFTypeRef?;return AXUIElementCopyAttributeValue(x,k as CFString,&a) == .success ? a:nil}
func kids(_ x:AXUIElement)->[AXUIElement]{v(x,kAXChildrenAttribute) as? [AXUIElement] ?? []}
let op=CommandLine.arguments[1]
let win=(v(el,kAXWindowsAttribute) as? [AXUIElement] ?? []).first{(v($0,kAXTitleAttribute) as? String)=="Hermes"}!
if op=="status"{print("fullscreen",v(win,"AXFullScreen") as? Bool ?? false)}
else if op=="full" || op=="normal" {
 let a=AXUIElementSetAttributeValue(win,"AXFullScreen" as CFString,op=="full" ? kCFBooleanTrue : kCFBooleanFalse)
 print("fullscreen-action",a.rawValue)
} else if op=="fill" {
 let bar=v(el,kAXMenuBarAttribute)! as! AXUIElement
 let item=kids(bar).first{v($0,kAXTitleAttribute) as? String=="Window"}!
 _=AXUIElementPerformAction(item,kAXPressAction as CFString);Thread.sleep(forTimeInterval:0.15)
 let menu=kids(item)[0];let fill=kids(menu).first{v($0,kAXTitleAttribute) as? String=="Fill"}!
 print("fill",AXUIElementPerformAction(fill,kAXPressAction as CFString).rawValue)
} else {
 let btn=v(win,kAXZoomButtonAttribute)! as! AXUIElement
 print("zoom-action",AXUIElementPerformAction(btn,kAXPressAction as CFString).rawValue)
}
