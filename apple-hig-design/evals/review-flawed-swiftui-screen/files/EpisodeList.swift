import SwiftUI

struct Episode: Identifiable {
    let id = UUID()
    var title: String
    var show: String
    var minutes: Int
}

struct RootView: View {
    var body: some View {
        TabView {
            EpisodeListView()
                .tabItem { Label("Episodes", systemImage: "list.bullet") }
            Text("Library")
                .tabItem { Label("Library", systemImage: "books.vertical") }
            Text("New")
                .tabItem { Label("Add Podcast", systemImage: "plus.circle") }
        }
        .onAppear {
            let appearance = UITabBarAppearance()
            appearance.backgroundColor = UIColor(red: 0.42, green: 0.16, blue: 0.75, alpha: 1)
            UITabBar.appearance().standardAppearance = appearance
            UITabBar.appearance().scrollEdgeAppearance = appearance
        }
    }
}

struct EpisodeListView: View {
    @State private var episodes: [Episode] = [
        Episode(title: "The Future of Cities", show: "Urban Talk", minutes: 42),
        Episode(title: "Deep Sea Mysteries", show: "Ocean Hour", minutes: 58)
    ]
    @State private var showingDetails = false

    var body: some View {
        NavigationStack {
            ScrollView {
                VStack(spacing: 4) {
                    ForEach(episodes) { episode in
                        HStack {
                            VStack(alignment: .leading) {
                                Text(episode.title)
                                    .font(.system(size: 15, weight: .light))
                                    .foregroundColor(Color(red: 0.1, green: 0.1, blue: 0.1))
                                Text(episode.show.uppercased())
                                    .font(.system(size: 9))
                                    .foregroundColor(.gray)
                            }
                            Spacer()
                            Button {
                                // play
                            } label: {
                                Image(systemName: "play.fill")
                                    .frame(width: 30, height: 30)
                                    .glassEffect()
                            }
                        }
                        .padding()
                        .glassEffect(in: .rect(cornerRadius: 12))
                        .onTapGesture { showingDetails = true }
                    }
                }
            }
            .background(Color.white)
            .navigationTitle("Podcastly")
            .toolbarBackground(Color.purple, for: .navigationBar)
            .toolbarBackground(.visible, for: .navigationBar)
            .toolbar {
                ToolbarItem(placement: .topBarTrailing) {
                    Button { } label: { Image(systemName: "slider.horizontal.3") }
                        .buttonStyle(.glassProminent)
                }
                ToolbarItem(placement: .topBarTrailing) {
                    Button { } label: { Image(systemName: "square.and.arrow.down") }
                        .buttonStyle(.glassProminent)
                }
            }
            .sheet(isPresented: $showingDetails) {
                NavigationStack {
                    Text("Episode details")
                        .toolbar {
                            ToolbarItem(placement: .topBarLeading) {
                                Button("< Back") { showingDetails = false }
                            }
                            ToolbarItem(placement: .topBarTrailing) {
                                Button("Done") { showingDetails = false }
                            }
                        }
                }
                .presentationDetents([.large])
                .interactiveDismissDisabled(true)
            }
        }
    }
}
