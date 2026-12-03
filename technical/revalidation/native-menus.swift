import AppKit
import ApplicationServices
import Foundation
guard let app=NSRunningApplication.runningApplications(withBundleIdentifier:"com.nousresearch.hermes").first else { fatalError("App missing") }
let el=AXUIElementCreateApplication(app.processIdentifier)
func val(_ e:AXUIElement,_ attr:String)->CFTypeRef? {var x:CFTypeRef?;let err=AXUIElementCopyAttributeValue(e,attr as CFString,&x);return err == .success ? x:nil}
let bar=val(el,kAXMenuBarAttribute)! as! AXUIElement
func children(_ x:AXUIElement)->[AXUIElement]{val(x,kAXChildrenAttribute) as? [AXUIElement] ?? []}
func title(_ x:AXUIElement)->String{val(x,kAXTitleAttribute) as? String ?? ""}
var results=[String:[String]]()
for item in children(bar) where ["View","Hermes","Help","File","Window"].contains(title(item)) {
 let name=title(item)
 let err=AXUIElementPerformAction(item,kAXPressAction as CFString)
 Thread.sleep(forTimeInterval:0.14)
 let menu=children(item).first
 guard let menu=menu else {continue}
 results[name]=children(menu).map(title)
 _=AXUIElementPerformAction(menu,kAXCancelAction as CFString)
 Thread.sleep(forTimeInterval:0.1)
 print(name,err.rawValue,results[name]!)
}
let data=try JSONSerialization.data(withJSONObject:results,options:[.prettyPrinted,.sortedKeys])
try data.write(to:URL(fileURLWithPath:CommandLine.arguments[1]))
