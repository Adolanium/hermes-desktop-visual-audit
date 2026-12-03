import AppKit
import ApplicationServices
import Foundation
let app=NSRunningApplication.runningApplications(withBundleIdentifier:"com.nousresearch.hermes").first!
app.activate(options:[.activateAllWindows]);Thread.sleep(forTimeInterval:0.25)
func val(_ e:AXUIElement,_ key:String)->CFTypeRef?{var v:CFTypeRef?;return AXUIElementCopyAttributeValue(e,key as CFString,&v) == .success ? v:nil}
func children(_ e:AXUIElement)->[AXUIElement]{val(e,kAXChildrenAttribute) as? [AXUIElement] ?? []}
func rect(_ e:AXUIElement)->CGRect?{guard let pa=val(e,kAXPositionAttribute),let sa=val(e,kAXSizeAttribute) else{return nil};var p=CGPoint.zero;var s=CGSize.zero;guard AXValueGetValue(pa as! AXValue,.cgPoint,&p), AXValueGetValue(sa as! AXValue,.cgSize,&s) else{return nil};return CGRect(origin:p,size:s)}
let bar=val(AXUIElementCreateApplication(app.processIdentifier),kAXMenuBarAttribute)! as! AXUIElement
for item in children(bar){let title=val(item,kAXTitleAttribute) as? String ?? "";guard ["Hermes","View","Help"].contains(title) else{continue}
 _=AXUIElementPerformAction(item,kAXPressAction as CFString);Thread.sleep(forTimeInterval:0.25)
 guard let menu=children(item).first else{continue}
 if let b=rect(menu),b.width>0,b.height>0{let a=Process();a.executableURL=URL(fileURLWithPath:"/usr/sbin/screencapture");a.arguments=["-x","-R\(Int(b.minX)),\(Int(b.minY)),\(Int(b.width)),\(Int(b.height))","evidence/screenshots/original/R3-remaining-native-"+title.lowercased()+".png"];try a.run();a.waitUntilExit();print(title,b,a.terminationStatus)}
 _=AXUIElementPerformAction(menu,kAXCancelAction as CFString);Thread.sleep(forTimeInterval:0.1)
}
