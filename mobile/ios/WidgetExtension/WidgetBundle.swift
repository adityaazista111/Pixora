import SwiftUI
import WidgetKit

@main
struct PixoraWidgetBundle: WidgetBundle {
  var body: some Widget {
    PixoraRandomWidget()
    PixoraMemoryWidget()
  }
}
