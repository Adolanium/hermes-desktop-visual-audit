import Cocoa
import ApplicationServices
import Foundation
let app=NSRunningApplication.runningApplications(withBundleIdentifier:"com.nousresearch.hermes").first!
let root=AXUIElementCreateApplication(app.processIdentifier)
func attr(_ e:AXUIElement,_ k:String)->CFTypeRef? { var v:CFTypeRef?;return AXUIElementCopyAttributeValue(e,k as CFString,&v) == .success ? v:nil }
func children(_ e:AXUIElement)->[AXUIElement]{attr(e,kAXChildrenAttribute) as? [AXUIElement] ?? []}
func title(_ e:AXUIElement)->String{attr(e,kAXTitleAttribute) as? String ?? ""}
let bar=attr(root,kAXMenuBarAttribute)! as! AXUIElement
let help=children(bar).first{title($0)=="Help"}!
_=AXUIElementPerformAction(help,kAXPressAction as CFString)
Thread.sleep(forTimeInterval:0.12)
let item=children(children(help)[0]).first{title($0)=="Check for Updates…"}!
print("Native check menu result",AXUIElementPerformAction(item,kAXPressAction as CFString).rawValue)
