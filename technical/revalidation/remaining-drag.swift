import AppKit
import ApplicationServices
import Foundation
let args=CommandLine.arguments
let finder=NSRunningApplication.runningApplications(withBundleIdentifier:"com.apple.finder").first!
let ax=AXUIElementCreateApplication(finder.processIdentifier)
func at(_ e:AXUIElement,_ key:String)->CFTypeRef?{var v:CFTypeRef?;return AXUIElementCopyAttributeValue(e,key as CFString,&v) == .success ? v:nil}
func term(_ e:AXUIElement,_ key:String)->String {at(e,key) as? String ?? ""}
func children(_ e:AXUIElement)->[AXUIElement]{at(e,kAXChildrenAttribute) as? [AXUIElement] ?? []}
func pos(_ e:AXUIElement)->CGRect?{guard let vp=at(e,kAXPositionAttribute),let vs=at(e,kAXSizeAttribute) else{return nil};var p=CGPoint.zero;var s=CGSize.zero;guard AXValueGetValue(vp as! AXValue,.cgPoint,&p),AXValueGetValue(vs as! AXValue,.cgSize,&s) else{return nil};return CGRect(origin:p,size:s)}
guard let w=(at(ax,kAXWindowsAttribute) as? [AXUIElement])?.first(where:{term($0,kAXTitleAttribute)=="drop-fixtures"}) else{fatalError("The disposable Finder window is not open")}
func search(_ e:AXUIElement, _ depth:Int)->[CGRect]{
 if depth>12{return []};let name=term(e,kAXValueAttribute),title=term(e,kAXTitleAttribute),desc=term(e,kAXDescriptionAttribute)
 if [name,title,desc].contains(where:{$0.hasPrefix(args[1])}),let r=pos(e),r.width>0&&r.height>0{return [r]}
 return children(e).flatMap{search($0,depth+1)}
}
guard let box=search(w,0).first else{print("Missing disposable row",args[1]);exit(2)}
let source=CGPoint(x:box.minX+min(34,box.width/2),y:box.midY)
if args.count<4 {print("Source",source);exit(0)}
let destination=CGPoint(x:Double(args[2])!,y:Double(args[3])!)
func event(_ type:CGEventType,_ p:CGPoint){let e=CGEvent(mouseEventSource:nil,mouseType:type,mouseCursorPosition:p,mouseButton:.left)!;e.post(tap:.cghidEventTap)}
_ = AXUIElementPerformAction(w,kAXRaiseAction as CFString);finder.activate(options:[]);Thread.sleep(forTimeInterval:0.14)
event(.mouseMoved,source);event(.leftMouseDown,source);Thread.sleep(forTimeInterval:0.28)
for i in 1...34 {let k=Double(i)/34.0;let p=CGPoint(x:source.x+(destination.x-source.x)*k,y:source.y+(destination.y-source.y)*k);event(.leftMouseDragged,p);Thread.sleep(forTimeInterval:0.018)}
Thread.sleep(forTimeInterval:0.38);event(.leftMouseUp,destination);print("Finder drag",args[1],source,"to",destination)
