"""Settings.ini comment blocks in every language Palworld ships but English.

Run: python tools/lang/settings_hints.py -> writes Assets/Settings Translations/<code>.ini, one whole
Settings.ini per language. English is Assets/Settings.ini itself, the source every file is built from:
each block's own text is swapped for the translation below, and its "One of:" and "Range:" lines,
every key=value line and its default stay exactly as in English, since config managers read them.
At game start the mod rewrites the player's Settings.ini from the file for the game's language,
keeping every value the player set (Settings::LocalizeComments).
"""
from pathlib import Path
import textwrap

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "Assets" / "Settings.ini"
OUT = ROOT / "Assets" / "Settings Translations"
# Kept verbatim in every language: a config manager reads them as a dropdown or a range.
MACHINE_PREFIXES = ("; One of:", "; Range:")
WIDTH = 95

BLOCKS = ["header", "ToggleUnreadKey", "ClearAllKey", "MarkAllSeenKey", "RememberState", "ShowMarkAllSeenButton",
          "DefaultSort", "DefaultSortDescending", "DefaultUnreadOnly", "DefaultSearchTargets", "CheckForUpdates",
          "VerboseLogging", "LiveReloadSeconds"]

T = {}

T["ja"] = dict(
    header="Palpedia Enhancer の設定です。ゲーム中に編集して保存すると、再起動なしですぐに反映されます(末尾の LiveReloadSeconds を参照)。DefaultXxx の 3 つの設定はパル図鑑を開いたときの状態なので、次に開いたときに反映されます。このファイルは Assets フォルダーにあり、MOD の更新で置き換えられます。キー名は英字、数字、F1 から F12 のいずれかで、先頭に Ctrl+、Shift+、Alt+ を付けられます。None で割り当てを解除します。読めない値は UE4SS.log に記録され、その設定は既定値のままになります。",
    ToggleUnreadKey="まだ開いていないパル図鑑の項目だけを表示するホットキー。N、F7、Ctrl+N などのキー名。None で解除します。",
    ClearAllKey="すべてのフィルター、並び順、検索対象を下の既定値に戻すホットキー。N、F7、Ctrl+N などのキー名。None で解除します。",
    MarkAllSeenKey="未読のパル図鑑項目をすべて既読にするホットキー。「すべて既読にする」ボタンと同じです。N、F7、Ctrl+N などのキー名。None で解除します。",
    RememberState="パル図鑑を閉じて開き直しても、フィルター、並び順、検索対象を保持します。ゲームを再起動すると下の既定値に戻ります。",
    ShowMarkAllSeenButton="ステータスタブの横に「すべて既読にする」ボタンを表示します。上の MarkAllSeenKey ホットキーはボタンの表示に関係なく使えます。",
    DefaultSort="パル図鑑を開いたときの並び順で、「すべて解除」で戻る並び順でもあります。",
    DefaultSortDescending="その並び順を逆にして開き、最後または最大の項目を先頭にします。",
    DefaultUnreadOnly="まだ開いていない項目だけを表示した状態でパル図鑑を開きます。",
    DefaultSearchTargets="パル図鑑を開いたときに検索ボックスが探す対象。複数ある場合はカンマでつなぎます。",
    CheckForUpdates="ゲーム起動ごとに 1 回、alkeari.com にこの MOD の最新の公開バージョンを問い合わせ、インストール済みより新しい場合だけ通知します。送信するのはその 1 件の問い合わせだけです。",
    VerboseLogging="パル図鑑を開くたびの診断情報を UE4SS.log に書き込みます。不具合を報告するとき以外はオフのままにしてください。",
    LiveReloadSeconds="このファイルの編集を確認する間隔(秒)。0 で確認をやめ、設定はゲーム起動時にだけ読み込まれます。",
)

T["zh-Hans"] = dict(
    header="Palpedia Enhancer 设置。可在游戏运行时编辑并保存:模组会发现更改并立即应用,无需重启(见底部的 LiveReloadSeconds)。三个 DefaultXxx 设置决定帕鲁图鉴打开时的状态,因此在下次打开时生效。此文件位于模组的 Assets 文件夹中,模组更新时会被替换。下面的每个按键名都是一个字母、数字或 F1 到 F12,可加 Ctrl+、Shift+ 和 Alt+ 前缀,None 表示取消绑定。无法读取的值会记录到 UE4SS.log,该设置保持默认值。",
    ToggleUnreadKey="只显示你尚未打开的帕鲁图鉴条目的快捷键。按键名如 N、F7 或 Ctrl+N;None 取消绑定。",
    ClearAllKey="把所有筛选、排序和搜索目标恢复为下方默认值的快捷键。按键名如 N、F7 或 Ctrl+N;None 取消绑定。",
    MarkAllSeenKey="把所有未读帕鲁图鉴条目标为已读的快捷键,与“全部标为已读”按钮相同。按键名如 N、F7 或 Ctrl+N;None 取消绑定。",
    RememberState="关闭并重新打开帕鲁图鉴时保留筛选、排序和搜索目标。重启游戏后仍会恢复为下方默认值。",
    ShowMarkAllSeenButton="在属性标签旁显示“全部标为已读”按钮。无论是否显示按钮,上方的 MarkAllSeenKey 快捷键都可用。",
    DefaultSort="帕鲁图鉴打开时的排序,也是“全部清除”恢复到的排序。",
    DefaultSortDescending="以倒序打开该排序,使最后或最高的条目排在最前。",
    DefaultUnreadOnly="打开帕鲁图鉴时就只显示你尚未打开的条目。",
    DefaultSearchTargets="帕鲁图鉴打开时搜索框查找的范围,多个时用逗号连接。",
    CheckForUpdates="每次启动游戏时向 alkeari.com 查询一次此模组最新发布的版本,仅当比已安装的版本新时才显示通知。除这一次请求外不发送任何内容。",
    VerboseLogging="每次打开帕鲁图鉴时把诊断信息写入 UE4SS.log。除非报告问题,否则请保持关闭。",
    LiveReloadSeconds="检查此文件是否被编辑的间隔(秒)。0 关闭检查,此时设置只在游戏启动时读取。",
)

T["zh-Hant"] = dict(
    header="Palpedia Enhancer 設定。可在遊戲執行時編輯並儲存:模組會發現變更並立即套用,無需重新啟動(見底部的 LiveReloadSeconds)。三個 DefaultXxx 設定決定帕魯圖鑑開啟時的狀態,因此在下次開啟時生效。此檔案位於模組的 Assets 資料夾中,模組更新時會被取代。下面的每個按鍵名稱都是一個字母、數字或 F1 到 F12,可加 Ctrl+、Shift+ 和 Alt+ 前綴,None 表示取消綁定。無法讀取的值會記錄到 UE4SS.log,該設定保持預設值。",
    ToggleUnreadKey="只顯示你尚未開啟的帕魯圖鑑條目的快速鍵。按鍵名稱如 N、F7 或 Ctrl+N;None 取消綁定。",
    ClearAllKey="把所有篩選、排序和搜尋目標恢復為下方預設值的快速鍵。按鍵名稱如 N、F7 或 Ctrl+N;None 取消綁定。",
    MarkAllSeenKey="把所有未讀帕魯圖鑑條目標為已讀的快速鍵,與「全部標為已讀」按鈕相同。按鍵名稱如 N、F7 或 Ctrl+N;None 取消綁定。",
    RememberState="關閉並重新開啟帕魯圖鑑時保留篩選、排序和搜尋目標。重新啟動遊戲後仍會恢復為下方預設值。",
    ShowMarkAllSeenButton="在屬性分頁旁顯示「全部標為已讀」按鈕。無論是否顯示按鈕,上方的 MarkAllSeenKey 快速鍵都可用。",
    DefaultSort="帕魯圖鑑開啟時的排序,也是「全部清除」恢復到的排序。",
    DefaultSortDescending="以倒序開啟該排序,使最後或最高的條目排在最前。",
    DefaultUnreadOnly="開啟帕魯圖鑑時就只顯示你尚未開啟的條目。",
    DefaultSearchTargets="帕魯圖鑑開啟時搜尋框查找的範圍,多個時用逗號連接。",
    CheckForUpdates="每次啟動遊戲時向 alkeari.com 查詢一次此模組最新發布的版本,僅當比已安裝的版本新時才顯示通知。除這一次請求外不傳送任何內容。",
    VerboseLogging="每次開啟帕魯圖鑑時把診斷資訊寫入 UE4SS.log。除非回報問題,否則請保持關閉。",
    LiveReloadSeconds="檢查此檔案是否被編輯的間隔(秒)。0 關閉檢查,此時設定只在遊戲啟動時讀取。",
)

T["ko"] = dict(
    header="Palpedia Enhancer 설정입니다. 게임 실행 중에 편집하고 저장하면 모드가 변경을 감지해 재시작 없이 바로 적용합니다(맨 아래 LiveReloadSeconds 참고). DefaultXxx 설정 세 가지는 팰 도감을 열 때의 상태이므로 다음에 열 때 적용됩니다. 이 파일은 모드의 Assets 폴더에 있으며 모드를 업데이트하면 교체됩니다. 아래의 키 이름은 모두 문자, 숫자 또는 F1부터 F12이며 Ctrl+, Shift+, Alt+ 접두사를 붙일 수 있고, None은 할당을 해제합니다. 읽을 수 없는 값은 UE4SS.log에 기록되고 해당 설정은 기본값을 유지합니다.",
    ToggleUnreadKey="아직 열지 않은 팰 도감 항목만 표시하는 단축키. N, F7, Ctrl+N 같은 키 이름이며 None은 해제합니다.",
    ClearAllKey="모든 필터, 정렬, 검색 대상을 아래 기본값으로 되돌리는 단축키. N, F7, Ctrl+N 같은 키 이름이며 None은 해제합니다.",
    MarkAllSeenKey="읽지 않은 팰 도감 항목을 모두 읽음으로 표시하는 단축키로, '모두 읽음으로 표시' 버튼과 같습니다. N, F7, Ctrl+N 같은 키 이름이며 None은 해제합니다.",
    RememberState="팰 도감을 닫았다 다시 열어도 필터, 정렬, 검색 대상을 유지합니다. 게임을 다시 시작하면 아래 기본값으로 돌아갑니다.",
    ShowMarkAllSeenButton="스탯 탭 옆에 '모두 읽음으로 표시' 버튼을 표시합니다. 위의 MarkAllSeenKey 단축키는 버튼 표시 여부와 관계없이 작동합니다.",
    DefaultSort="팰 도감을 열 때의 정렬 순서이며 '모두 해제'로 돌아가는 순서이기도 합니다.",
    DefaultSortDescending="그 정렬을 반대로 열어 마지막 또는 가장 높은 항목이 먼저 오게 합니다.",
    DefaultUnreadOnly="아직 열지 않은 항목만 표시한 상태로 팰 도감을 엽니다.",
    DefaultSearchTargets="팰 도감을 열 때 검색창이 찾는 대상. 여러 개면 쉼표로 연결합니다.",
    CheckForUpdates="게임을 시작할 때마다 한 번 alkeari.com에 이 모드의 최신 공개 버전을 물어보고, 설치된 버전보다 새로울 때만 알림을 표시합니다. 그 요청 하나 외에는 아무것도 보내지 않습니다.",
    VerboseLogging="팰 도감을 열 때마다 진단 정보를 UE4SS.log에 기록합니다. 버그를 보고할 때가 아니면 꺼 두세요.",
    LiveReloadSeconds="이 파일의 편집을 확인하는 간격(초). 0이면 확인을 끄고 설정은 게임을 시작할 때만 읽습니다.",
)

T["fr"] = dict(
    header="Réglages de Palpedia Enhancer. Modifiez et enregistrez pendant que le jeu tourne : le mod remarque le changement et l'applique, sans relancer (voir LiveReloadSeconds en bas). Les trois réglages DefaultXxx décrivent l'ouverture du Paldeck, ils prennent donc effet à sa prochaine ouverture. Ce fichier se trouve dans le dossier Assets du mod et est remplacé quand le mod est mis à jour. Chaque nom de touche ci-dessous est une lettre, un chiffre ou F1 à F12, avec les préfixes facultatifs Ctrl+, Shift+ et Alt+, et None pour ne rien assigner. Une valeur illisible est signalée dans UE4SS.log et le réglage garde sa valeur par défaut.",
    ToggleUnreadKey="Raccourci qui n'affiche que les entrées du Paldeck que vous n'avez pas encore ouvertes. Un nom de touche comme N, F7 ou Ctrl+N ; None le désassigne.",
    ClearAllKey="Raccourci qui remet chaque filtre, tri et cible de recherche aux valeurs par défaut ci-dessous. Un nom de touche comme N, F7 ou Ctrl+N ; None le désassigne.",
    MarkAllSeenKey="Raccourci qui marque toutes les entrées non lues du Paldeck comme ouvertes, comme le bouton « Tout marquer comme vu ». Un nom de touche comme N, F7 ou Ctrl+N ; None le désassigne.",
    RememberState="Garder vos filtres, votre tri et vos cibles de recherche quand vous fermez et rouvrez le Paldeck. Ils reviennent quand même aux valeurs par défaut ci-dessous au redémarrage du jeu.",
    ShowMarkAllSeenButton="Afficher le bouton « Tout marquer comme vu » à côté de l'onglet des statistiques. Le raccourci MarkAllSeenKey ci-dessus fonctionne que le bouton soit affiché ou non.",
    DefaultSort="L'ordre dans lequel la liste du Paldeck s'ouvre, et celui auquel « Tout effacer » revient.",
    DefaultSortDescending="Ouvrir le Paldeck avec cet ordre inversé, pour que la dernière ou la plus haute entrée vienne en premier.",
    DefaultUnreadOnly="Ouvrir le Paldeck en n'affichant déjà que les entrées que vous n'avez pas encore ouvertes.",
    DefaultSearchTargets="Là où cherche la barre de recherche à l'ouverture du Paldeck, séparé par des virgules s'il y en a plusieurs.",
    CheckForUpdates="Une fois par lancement du jeu, demander à alkeari.com la dernière version publiée de ce mod et n'afficher un avis que si elle est plus récente que celle installée. Rien d'autre n'est envoyé que cette requête.",
    VerboseLogging="Écrire des diagnostics dans UE4SS.log à chaque ouverture. Laissez désactivé sauf pour signaler un bug.",
    LiveReloadSeconds="Fréquence de vérification d'une modification de ce fichier, en secondes. 0 désactive la vérification, et les réglages ne sont alors lus qu'au lancement du jeu.",
)

T["de"] = dict(
    header="Einstellungen von Palpedia Enhancer. Bearbeiten und speichern, während das Spiel läuft: Der Mod bemerkt die Änderung und wendet sie ohne Neustart an (siehe LiveReloadSeconds ganz unten). Die drei DefaultXxx-Einstellungen beschreiben, wie sich die Palpedia öffnet, und wirken daher beim nächsten Öffnen. Diese Datei liegt im Assets-Ordner des Mods und wird bei einem Update des Mods ersetzt. Jeder Tastenname unten ist ein Buchstabe, eine Ziffer oder F1 bis F12, mit optionalen Präfixen Ctrl+, Shift+ und Alt+; None hebt die Belegung auf. Ein unlesbarer Wert wird in UE4SS.log gemeldet und die Einstellung behält ihren Standard.",
    ToggleUnreadKey="Tastenkürzel, das nur die Palpedia-Einträge zeigt, die Sie noch nicht geöffnet haben. Ein Tastenname wie N, F7 oder Ctrl+N; None hebt die Belegung auf.",
    ClearAllKey="Tastenkürzel, das jeden Filter, jede Sortierung und jedes Suchziel auf die Standards unten zurücksetzt. Ein Tastenname wie N, F7 oder Ctrl+N; None hebt die Belegung auf.",
    MarkAllSeenKey="Tastenkürzel, das jeden ungelesenen Palpedia-Eintrag als geöffnet markiert, wie die Schaltfläche „Alle als gesehen markieren“. Ein Tastenname wie N, F7 oder Ctrl+N; None hebt die Belegung auf.",
    RememberState="Filter, Sortierung und Suchziele behalten, wenn Sie die Palpedia schließen und wieder öffnen. Nach einem Neustart des Spiels gelten wieder die Standards unten.",
    ShowMarkAllSeenButton="Die Schaltfläche „Alle als gesehen markieren“ neben dem Werte-Reiter zeigen. Das Tastenkürzel MarkAllSeenKey oben funktioniert, ob die Schaltfläche gezeigt wird oder nicht.",
    DefaultSort="Die Reihenfolge, in der sich die Palpedia-Liste öffnet, und die, zu der „Alle löschen“ zurückkehrt.",
    DefaultSortDescending="Die Palpedia mit umgekehrter Reihenfolge öffnen, sodass der letzte oder höchste Eintrag zuerst kommt.",
    DefaultUnreadOnly="Die Palpedia schon so öffnen, dass nur Einträge zu sehen sind, die Sie noch nicht geöffnet haben.",
    DefaultSearchTargets="Worin das Suchfeld beim Öffnen der Palpedia sucht, bei mehreren mit Kommas verbunden.",
    CheckForUpdates="Einmal pro Spielstart bei alkeari.com die neueste veröffentlichte Version dieses Mods abfragen und nur dann einen Hinweis zeigen, wenn sie neuer als die installierte ist. Außer dieser einen Anfrage wird nichts gesendet.",
    VerboseLogging="Bei jedem Öffnen Diagnosen in UE4SS.log schreiben. Ausgeschaltet lassen, außer beim Melden eines Fehlers.",
    LiveReloadSeconds="Wie oft diese Datei auf eine Änderung geprüft wird, in Sekunden. 0 schaltet die Prüfung aus; die Einstellungen werden dann nur beim Spielstart gelesen.",
)

T["es"] = dict(
    header="Ajustes de Palpedia Enhancer. Edita y guarda con el juego abierto: el mod nota el cambio y lo aplica sin reiniciar (consulta LiveReloadSeconds al final). Los tres ajustes DefaultXxx describen cómo se abre la Paldex, así que se aplican la próxima vez que la abras. Este archivo está en la carpeta Assets del mod y se reemplaza cuando el mod se actualiza. Cada nombre de tecla de abajo es una letra, un dígito o de F1 a F12, con los prefijos opcionales Ctrl+, Shift+ y Alt+, y None para no asignar nada. Un valor que no se puede leer se informa en UE4SS.log y el ajuste conserva su valor por defecto.",
    ToggleUnreadKey="Atajo que muestra solo las entradas de la Paldex que aún no has abierto. Un nombre de tecla como N, F7 o Ctrl+N; None lo desasigna.",
    ClearAllKey="Atajo que devuelve cada filtro, orden y objetivo de búsqueda a los valores por defecto de abajo. Un nombre de tecla como N, F7 o Ctrl+N; None lo desasigna.",
    MarkAllSeenKey="Atajo que marca como abiertas todas las entradas no leídas de la Paldex, igual que el botón «Marcar todo como visto». Un nombre de tecla como N, F7 o Ctrl+N; None lo desasigna.",
    RememberState="Conservar tus filtros, orden y objetivos de búsqueda al cerrar y volver a abrir la Paldex. Aun así vuelven a los valores por defecto de abajo al reiniciar el juego.",
    ShowMarkAllSeenButton="Mostrar el botón «Marcar todo como visto» junto a la pestaña de estadísticas. El atajo MarkAllSeenKey de arriba funciona se muestre o no el botón.",
    DefaultSort="El orden en que se abre la lista de la Paldex, y al que vuelve «Borrar todo».",
    DefaultSortDescending="Abrir la Paldex con ese orden invertido, para que la última o la más alta vaya primero.",
    DefaultUnreadOnly="Abrir la Paldex mostrando ya solo las entradas que aún no has abierto.",
    DefaultSearchTargets="Dónde busca la barra de búsqueda al abrir la Paldex, unido con comas si hay más de uno.",
    CheckForUpdates="Una vez por inicio del juego, preguntar a alkeari.com por la versión publicada más reciente de este mod y mostrar un aviso solo si es más nueva que la instalada. No se envía nada más que esa solicitud.",
    VerboseLogging="Escribir diagnósticos en UE4SS.log cada vez que se abre. Déjalo desactivado salvo para informar de un error.",
    LiveReloadSeconds="Cada cuánto se comprueba si este archivo cambió, en segundos. 0 desactiva la comprobación, y entonces los ajustes solo se leen al iniciar el juego.",
)
T["es-MX"] = dict(T["es"])

T["it"] = dict(
    header="Impostazioni di Palpedia Enhancer. Modifica e salva mentre il gioco è in esecuzione: la mod nota la modifica e la applica, senza riavvio (vedi LiveReloadSeconds in fondo). Le tre impostazioni DefaultXxx descrivono come si apre il Paldeck, quindi valgono dalla prossima apertura. Questo file si trova nella cartella Assets della mod e viene sostituito quando la mod si aggiorna. Ogni nome di tasto qui sotto è una lettera, una cifra o da F1 a F12, con i prefissi facoltativi Ctrl+, Shift+ e Alt+, e None per non assegnarlo. Un valore illeggibile viene segnalato in UE4SS.log e l'impostazione mantiene il suo valore predefinito.",
    ToggleUnreadKey="Scorciatoia che mostra solo le voci del Paldeck che non hai ancora aperto. Un nome di tasto come N, F7 o Ctrl+N; None la rimuove.",
    ClearAllKey="Scorciatoia che riporta ogni filtro, ordinamento e campo di ricerca ai valori predefiniti qui sotto. Un nome di tasto come N, F7 o Ctrl+N; None la rimuove.",
    MarkAllSeenKey="Scorciatoia che segna come aperte tutte le voci non lette del Paldeck, come il pulsante «Segna tutto come visto». Un nome di tasto come N, F7 o Ctrl+N; None la rimuove.",
    RememberState="Mantieni filtri, ordinamento e campi di ricerca quando chiudi e riapri il Paldeck. Tornano comunque ai valori predefiniti qui sotto al riavvio del gioco.",
    ShowMarkAllSeenButton="Mostra il pulsante «Segna tutto come visto» accanto alla scheda delle statistiche. La scorciatoia MarkAllSeenKey qui sopra funziona che il pulsante sia mostrato o no.",
    DefaultSort="L'ordine in cui si apre l'elenco del Paldeck, e quello a cui riporta «Cancella tutto».",
    DefaultSortDescending="Apri il Paldeck con quell'ordine invertito, così l'ultima voce o la più alta viene per prima.",
    DefaultUnreadOnly="Apri il Paldeck mostrando già solo le voci che non hai ancora aperto.",
    DefaultSearchTargets="Dove cerca la casella di ricerca all'apertura del Paldeck, uniti da virgole se più di uno.",
    CheckForUpdates="Una volta per avvio del gioco, chiedi ad alkeari.com l'ultima versione pubblicata di questa mod e mostra un avviso solo se è più recente di quella installata. Non viene inviato altro che quella richiesta.",
    VerboseLogging="Scrivi diagnostica in UE4SS.log a ogni apertura. Lascia disattivato tranne per segnalare un bug.",
    LiveReloadSeconds="Ogni quanto viene controllata una modifica a questo file, in secondi. 0 disattiva il controllo, e le impostazioni vengono lette solo all'avvio del gioco.",
)

T["pt-BR"] = dict(
    header="Configurações do Palpedia Enhancer. Edite e salve com o jogo aberto: o mod percebe a mudança e a aplica sem reiniciar (veja LiveReloadSeconds no fim). As três configurações DefaultXxx descrevem como a Paldex abre, então valem na próxima vez que você abrir. Este arquivo fica na pasta Assets do mod e é substituído quando o mod é atualizado. Cada nome de tecla abaixo é uma letra, um dígito ou de F1 a F12, com os prefixos opcionais Ctrl+, Shift+ e Alt+, e None para desatribuir. Um valor que não pode ser lido é informado no UE4SS.log e a configuração mantém o padrão.",
    ToggleUnreadKey="Atalho que mostra só as entradas da Paldex que você ainda não abriu. Um nome de tecla como N, F7 ou Ctrl+N; None o desatribui.",
    ClearAllKey="Atalho que volta cada filtro, ordem e alvo de busca aos padrões abaixo. Um nome de tecla como N, F7 ou Ctrl+N; None o desatribui.",
    MarkAllSeenKey="Atalho que marca como abertas todas as entradas não lidas da Paldex, igual ao botão \"Marcar tudo como visto\". Um nome de tecla como N, F7 ou Ctrl+N; None o desatribui.",
    RememberState="Manter seus filtros, ordem e alvos de busca ao fechar e reabrir a Paldex. Eles ainda voltam aos padrões abaixo quando o jogo reinicia.",
    ShowMarkAllSeenButton="Mostrar o botão \"Marcar tudo como visto\" ao lado da aba de atributos. O atalho MarkAllSeenKey acima funciona com ou sem o botão.",
    DefaultSort="A ordem em que a lista da Paldex abre, e a que \"Limpar tudo\" restaura.",
    DefaultSortDescending="Abrir a Paldex com essa ordem invertida, para que a última ou a mais alta venha primeiro.",
    DefaultUnreadOnly="Abrir a Paldex já mostrando só as entradas que você ainda não abriu.",
    DefaultSearchTargets="Onde a caixa de busca procura quando a Paldex abre, unidos por vírgulas se houver mais de um.",
    CheckForUpdates="Uma vez por início do jogo, perguntar ao alkeari.com a versão publicada mais nova deste mod e mostrar um aviso só se for mais nova que a instalada. Nada além dessa solicitação é enviado.",
    VerboseLogging="Gravar diagnósticos no UE4SS.log a cada abertura. Deixe desligado, exceto para relatar um bug.",
    LiveReloadSeconds="Com que frequência este arquivo é verificado em busca de edição, em segundos. 0 desliga a verificação, e as configurações passam a ser lidas só ao iniciar o jogo.",
)

T["ru"] = dict(
    header="Настройки Palpedia Enhancer. Редактируйте и сохраняйте прямо во время игры: мод замечает изменение и применяет его без перезапуска (см. LiveReloadSeconds внизу). Три настройки DefaultXxx описывают, каким открывается Палдекс, поэтому действуют со следующего открытия. Этот файл лежит в папке Assets мода и заменяется при обновлении мода. Каждое имя клавиши ниже — буква, цифра или F1–F12 с необязательными приставками Ctrl+, Shift+ и Alt+; None снимает назначение. Нечитаемое значение записывается в UE4SS.log, а настройка сохраняет значение по умолчанию.",
    ToggleUnreadKey="Клавиша, которая показывает только записи Палдекса, которые вы ещё не открывали. Имя клавиши вроде N, F7 или Ctrl+N; None снимает назначение.",
    ClearAllKey="Клавиша, которая возвращает все фильтры, сортировку и области поиска к значениям по умолчанию ниже. Имя клавиши вроде N, F7 или Ctrl+N; None снимает назначение.",
    MarkAllSeenKey="Клавиша, которая отмечает все непрочитанные записи Палдекса открытыми, как кнопка «Отметить всё как просмотренное». Имя клавиши вроде N, F7 или Ctrl+N; None снимает назначение.",
    RememberState="Сохранять фильтры, сортировку и области поиска, когда вы закрываете и снова открываете Палдекс. После перезапуска игры они всё равно возвращаются к значениям ниже.",
    ShowMarkAllSeenButton="Показывать кнопку «Отметить всё как просмотренное» рядом с вкладкой характеристик. Клавиша MarkAllSeenKey выше работает независимо от кнопки.",
    DefaultSort="Порядок, в котором открывается список Палдекса, и к которому возвращает «Сбросить всё».",
    DefaultSortDescending="Открывать Палдекс с обратным порядком, чтобы последняя или наибольшая запись шла первой.",
    DefaultUnreadOnly="Открывать Палдекс сразу только с записями, которые вы ещё не открывали.",
    DefaultSearchTargets="Где ищет строка поиска при открытии Палдекса; несколько значений через запятую.",
    CheckForUpdates="Раз за запуск игры запрашивать у alkeari.com последнюю опубликованную версию мода и показывать уведомление, только если она новее установленной. Кроме этого одного запроса ничего не отправляется.",
    VerboseLogging="Записывать диагностику в UE4SS.log при каждом открытии. Не включайте, кроме как для отчёта об ошибке.",
    LiveReloadSeconds="Как часто проверять этот файл на изменения, в секундах. 0 отключает проверку, и тогда настройки читаются только при запуске игры.",
)

T["pl"] = dict(
    header="Ustawienia Palpedia Enhancer. Edytuj i zapisuj w trakcie gry: mod zauważy zmianę i zastosuje ją bez ponownego uruchamiania (zobacz LiveReloadSeconds na dole). Trzy ustawienia DefaultXxx opisują, jak otwiera się Paldeks, więc działają od następnego otwarcia. Ten plik znajduje się w folderze Assets moda i jest zastępowany przy aktualizacji moda. Każda nazwa klawisza poniżej to litera, cyfra lub F1–F12, z opcjonalnymi przedrostkami Ctrl+, Shift+ i Alt+; None usuwa przypisanie. Wartość, której nie da się odczytać, trafia do UE4SS.log, a ustawienie zachowuje wartość domyślną.",
    ToggleUnreadKey="Skrót, który pokazuje tylko wpisy Paldeksu, których jeszcze nie otwarto. Nazwa klawisza, np. N, F7 lub Ctrl+N; None usuwa przypisanie.",
    ClearAllKey="Skrót, który przywraca każdy filtr, sortowanie i cel wyszukiwania do wartości domyślnych poniżej. Nazwa klawisza, np. N, F7 lub Ctrl+N; None usuwa przypisanie.",
    MarkAllSeenKey="Skrót, który oznacza wszystkie nieprzeczytane wpisy Paldeksu jako otwarte, tak jak przycisk „Oznacz wszystko jako obejrzane”. Nazwa klawisza, np. N, F7 lub Ctrl+N; None usuwa przypisanie.",
    RememberState="Zachowuj filtry, sortowanie i cele wyszukiwania po zamknięciu i ponownym otwarciu Paldeksu. Po ponownym uruchomieniu gry i tak wracają do wartości domyślnych poniżej.",
    ShowMarkAllSeenButton="Pokazuj przycisk „Oznacz wszystko jako obejrzane” obok karty statystyk. Skrót MarkAllSeenKey powyżej działa niezależnie od przycisku.",
    DefaultSort="Kolejność, w jakiej otwiera się lista Paldeksu, i ta, do której wraca „Wyczyść wszystko”.",
    DefaultSortDescending="Otwieraj Paldeks z odwróconą kolejnością, by ostatni lub najwyższy wpis był pierwszy.",
    DefaultUnreadOnly="Otwieraj Paldeks od razu tylko z wpisami, których jeszcze nie otwarto.",
    DefaultSearchTargets="Gdzie szuka pole wyszukiwania po otwarciu Paldeksu; kilka wartości oddziel przecinkami.",
    CheckForUpdates="Raz na uruchomienie gry zapytaj alkeari.com o najnowszą opublikowaną wersję tego moda i pokaż powiadomienie tylko wtedy, gdy jest nowsza od zainstalowanej. Poza tym jednym zapytaniem nic nie jest wysyłane.",
    VerboseLogging="Zapisuj diagnostykę do UE4SS.log przy każdym otwarciu. Zostaw wyłączone, chyba że zgłaszasz błąd.",
    LiveReloadSeconds="Jak często sprawdzać ten plik pod kątem zmian, w sekundach. 0 wyłącza sprawdzanie i ustawienia są wtedy czytane tylko przy starcie gry.",
)

T["th"] = dict(
    header="การตั้งค่าของ Palpedia Enhancer แก้ไขและบันทึกได้ขณะเล่นเกม: ม็อดจะเห็นการเปลี่ยนแปลงและใช้ทันทีโดยไม่ต้องเปิดเกมใหม่ (ดู LiveReloadSeconds ด้านล่างสุด) การตั้งค่า DefaultXxx ทั้งสามกำหนดสภาพตอนเปิดสมุดภาพพัล จึงมีผลในครั้งถัดไปที่เปิด ไฟล์นี้อยู่ในโฟลเดอร์ Assets ของม็อดและจะถูกแทนที่เมื่ออัปเดตม็อด ชื่อปุ่มด้านล่างแต่ละชื่อเป็นตัวอักษร ตัวเลข หรือ F1 ถึง F12 โดยเติม Ctrl+, Shift+ และ Alt+ ข้างหน้าได้ และ None คือยกเลิกการกำหนด ค่าที่อ่านไม่ได้จะถูกบันทึกใน UE4SS.log และการตั้งค่านั้นจะใช้ค่าเริ่มต้น",
    ToggleUnreadKey="ปุ่มลัดที่แสดงเฉพาะรายการในสมุดภาพพัลที่คุณยังไม่ได้เปิด ชื่อปุ่ม เช่น N, F7 หรือ Ctrl+N; None คือยกเลิก",
    ClearAllKey="ปุ่มลัดที่คืนค่าตัวกรอง การเรียงลำดับ และเป้าหมายการค้นหาทั้งหมดเป็นค่าเริ่มต้นด้านล่าง ชื่อปุ่ม เช่น N, F7 หรือ Ctrl+N; None คือยกเลิก",
    MarkAllSeenKey="ปุ่มลัดที่ทำเครื่องหมายรายการที่ยังไม่อ่านทั้งหมดในสมุดภาพพัลว่าเปิดแล้ว เหมือนปุ่ม \"ทำเครื่องหมายว่าดูแล้วทั้งหมด\" ชื่อปุ่ม เช่น N, F7 หรือ Ctrl+N; None คือยกเลิก",
    RememberState="จำตัวกรอง การเรียงลำดับ และเป้าหมายการค้นหาไว้เมื่อปิดแล้วเปิดสมุดภาพพัลใหม่ แต่จะกลับเป็นค่าเริ่มต้นด้านล่างเมื่อเริ่มเกมใหม่",
    ShowMarkAllSeenButton="แสดงปุ่ม \"ทำเครื่องหมายว่าดูแล้วทั้งหมด\" ข้างแท็บสถานะ ปุ่มลัด MarkAllSeenKey ด้านบนใช้ได้ไม่ว่าจะแสดงปุ่มหรือไม่",
    DefaultSort="ลำดับที่รายการสมุดภาพพัลใช้ตอนเปิด และเป็นลำดับที่ \"ล้างทั้งหมด\" ย้อนกลับไป",
    DefaultSortDescending="เปิดสมุดภาพพัลโดยกลับลำดับนั้น ให้รายการสุดท้ายหรือสูงสุดมาก่อน",
    DefaultUnreadOnly="เปิดสมุดภาพพัลโดยแสดงเฉพาะรายการที่คุณยังไม่ได้เปิดตั้งแต่แรก",
    DefaultSearchTargets="สิ่งที่ช่องค้นหาค้นเมื่อเปิดสมุดภาพพัล คั่นด้วยจุลภาคหากมีมากกว่าหนึ่ง",
    CheckForUpdates="ทุกครั้งที่เริ่มเกม ถาม alkeari.com หนึ่งครั้งถึงเวอร์ชันล่าสุดของม็อดนี้ และแสดงการแจ้งเตือนเฉพาะเมื่อใหม่กว่าที่ติดตั้งไว้ ไม่มีการส่งสิ่งอื่นนอกจากคำขอนั้น",
    VerboseLogging="เขียนข้อมูลวินิจฉัยลง UE4SS.log ทุกครั้งที่เปิด ปิดไว้เว้นแต่จะรายงานบั๊ก",
    LiveReloadSeconds="ความถี่ในการตรวจว่าไฟล์นี้ถูกแก้ไข เป็นวินาที 0 คือปิดการตรวจ และการตั้งค่าจะถูกอ่านเฉพาะตอนเริ่มเกม",
)

T["tr"] = dict(
    header="Palpedia Enhancer ayarları. Oyun açıkken düzenleyip kaydedin: mod değişikliği fark eder ve yeniden başlatmadan uygular (en alttaki LiveReloadSeconds'a bakın). Üç DefaultXxx ayarı Paldeck'in nasıl açıldığını belirler, bu yüzden bir sonraki açılışta geçerli olur. Bu dosya modun Assets klasöründedir ve mod güncellendiğinde değiştirilir. Aşağıdaki her tuş adı bir harf, rakam ya da F1 ile F12 arasıdır; isteğe bağlı Ctrl+, Shift+ ve Alt+ önekleri alır, None atamayı kaldırır. Okunamayan bir değer UE4SS.log'a yazılır ve ayar varsayılanında kalır.",
    ToggleUnreadKey="Yalnızca henüz açmadığınız Paldeck kayıtlarını gösteren kısayol. N, F7 veya Ctrl+N gibi bir tuş adı; None kaldırır.",
    ClearAllKey="Her filtreyi, sıralamayı ve arama hedefini aşağıdaki varsayılanlara döndüren kısayol. N, F7 veya Ctrl+N gibi bir tuş adı; None kaldırır.",
    MarkAllSeenKey="Okunmamış tüm Paldeck kayıtlarını açılmış olarak işaretleyen kısayol, \"Tümünü görüldü işaretle\" düğmesiyle aynı. N, F7 veya Ctrl+N gibi bir tuş adı; None kaldırır.",
    RememberState="Paldeck'i kapatıp yeniden açtığınızda filtreleri, sıralamayı ve arama hedeflerini koru. Oyunu yeniden başlattığınızda yine aşağıdaki varsayılanlara dönerler.",
    ShowMarkAllSeenButton="İstatistik sekmesinin yanında \"Tümünü görüldü işaretle\" düğmesini göster. Yukarıdaki MarkAllSeenKey kısayolu düğme gösterilse de gösterilmese de çalışır.",
    DefaultSort="Paldeck listesinin açıldığı sıra ve \"Tümünü temizle\"nin döndüğü sıra.",
    DefaultSortDescending="Paldeck'i o sıra ters çevrilmiş olarak aç; son veya en yüksek kayıt önce gelir.",
    DefaultUnreadOnly="Paldeck'i doğrudan yalnızca henüz açmadığınız kayıtları gösterecek şekilde aç.",
    DefaultSearchTargets="Paldeck açıldığında arama kutusunun aradığı yer; birden fazlaysa virgülle ayırın.",
    CheckForUpdates="Her oyun başlangıcında bir kez alkeari.com'a bu modun yayınlanmış en yeni sürümünü sor ve yalnızca kurulu olandan yeniyse bildirim göster. O tek istek dışında hiçbir şey gönderilmez.",
    VerboseLogging="Her açılışta UE4SS.log'a tanılama yaz. Hata bildirmiyorsanız kapalı bırakın.",
    LiveReloadSeconds="Bu dosyanın düzenlenip düzenlenmediğinin kaç saniyede bir kontrol edileceği. 0 kontrolü kapatır; ayarlar o zaman yalnızca oyun başlarken okunur.",
)

T["vi"] = dict(
    header="Cài đặt của Palpedia Enhancer. Sửa và lưu khi game đang chạy: mod nhận ra thay đổi và áp dụng ngay, không cần mở lại (xem LiveReloadSeconds ở cuối). Ba cài đặt DefaultXxx mô tả cách Paldeck mở ra, nên có hiệu lực ở lần mở tiếp theo. Tệp này nằm trong thư mục Assets của mod và bị thay thế khi mod cập nhật. Mỗi tên phím bên dưới là một chữ cái, một chữ số hoặc F1 đến F12, có thể thêm tiền tố Ctrl+, Shift+ và Alt+, còn None là bỏ gán. Giá trị không đọc được sẽ được ghi vào UE4SS.log và cài đặt giữ giá trị mặc định.",
    ToggleUnreadKey="Phím tắt chỉ hiện các mục Paldeck bạn chưa mở. Tên phím như N, F7 hoặc Ctrl+N; None để bỏ gán.",
    ClearAllKey="Phím tắt đưa mọi bộ lọc, cách sắp xếp và mục tìm kiếm về mặc định bên dưới. Tên phím như N, F7 hoặc Ctrl+N; None để bỏ gán.",
    MarkAllSeenKey="Phím tắt đánh dấu mọi mục Paldeck chưa đọc là đã mở, giống nút \"Đánh dấu tất cả đã xem\". Tên phím như N, F7 hoặc Ctrl+N; None để bỏ gán.",
    RememberState="Giữ bộ lọc, cách sắp xếp và mục tìm kiếm khi bạn đóng rồi mở lại Paldeck. Chúng vẫn trở về mặc định bên dưới khi khởi động lại game.",
    ShowMarkAllSeenButton="Hiện nút \"Đánh dấu tất cả đã xem\" cạnh thẻ chỉ số. Phím tắt MarkAllSeenKey ở trên hoạt động dù nút có hiện hay không.",
    DefaultSort="Thứ tự danh sách Paldeck khi mở, và là thứ tự mà \"Xóa tất cả\" quay về.",
    DefaultSortDescending="Mở Paldeck với thứ tự đó đảo ngược, để mục cuối hoặc cao nhất lên đầu.",
    DefaultUnreadOnly="Mở Paldeck với sẵn chỉ các mục bạn chưa mở.",
    DefaultSearchTargets="Nơi ô tìm kiếm tìm khi Paldeck mở, nối bằng dấu phẩy nếu nhiều hơn một.",
    CheckForUpdates="Mỗi lần khởi động game, hỏi alkeari.com một lần về phiên bản mới nhất đã phát hành của mod này và chỉ hiện thông báo khi nó mới hơn bản đã cài. Không gửi gì ngoài yêu cầu đó.",
    VerboseLogging="Ghi thông tin chẩn đoán vào UE4SS.log mỗi lần mở. Để tắt trừ khi báo lỗi.",
    LiveReloadSeconds="Bao lâu kiểm tra tệp này có bị sửa một lần, tính bằng giây. 0 tắt việc kiểm tra, và cài đặt khi đó chỉ được đọc lúc khởi động game.",
)

T["id"] = dict(
    header="Pengaturan Palpedia Enhancer. Edit dan simpan saat game berjalan: mod melihat perubahan dan langsung menerapkannya tanpa membuka ulang (lihat LiveReloadSeconds di bagian bawah). Tiga pengaturan DefaultXxx menentukan cara Paldeck terbuka, jadi berlaku saat Anda membukanya lagi. File ini ada di folder Assets mod dan diganti saat mod diperbarui. Setiap nama tombol di bawah adalah huruf, angka, atau F1 sampai F12, dengan awalan opsional Ctrl+, Shift+, dan Alt+, dan None untuk melepas. Nilai yang tidak bisa dibaca dilaporkan di UE4SS.log dan pengaturannya tetap memakai bawaan.",
    ToggleUnreadKey="Pintasan yang hanya menampilkan entri Paldeck yang belum Anda buka. Nama tombol seperti N, F7, atau Ctrl+N; None melepasnya.",
    ClearAllKey="Pintasan yang mengembalikan setiap filter, urutan, dan target pencarian ke bawaan di bawah. Nama tombol seperti N, F7, atau Ctrl+N; None melepasnya.",
    MarkAllSeenKey="Pintasan yang menandai semua entri Paldeck yang belum dibaca sebagai sudah dibuka, sama seperti tombol \"Tandai semua sudah dilihat\". Nama tombol seperti N, F7, atau Ctrl+N; None melepasnya.",
    RememberState="Simpan filter, urutan, dan target pencarian saat Anda menutup lalu membuka lagi Paldeck. Semuanya tetap kembali ke bawaan di bawah saat game dimulai ulang.",
    ShowMarkAllSeenButton="Tampilkan tombol \"Tandai semua sudah dilihat\" di samping tab statistik. Pintasan MarkAllSeenKey di atas tetap bekerja, ditampilkan atau tidak tombolnya.",
    DefaultSort="Urutan saat daftar Paldeck terbuka, dan urutan yang dikembalikan oleh \"Hapus semua\".",
    DefaultSortDescending="Buka Paldeck dengan urutan itu dibalik, sehingga entri terakhir atau tertinggi di depan.",
    DefaultUnreadOnly="Buka Paldeck langsung hanya menampilkan entri yang belum Anda buka.",
    DefaultSearchTargets="Tempat kotak pencarian mencari saat Paldeck terbuka, dipisah koma jika lebih dari satu.",
    CheckForUpdates="Sekali setiap game dimulai, tanyakan ke alkeari.com versi terbaru mod ini yang dirilis dan tampilkan pemberitahuan hanya jika lebih baru dari yang terpasang. Tidak ada yang dikirim selain permintaan itu.",
    VerboseLogging="Tulis diagnostik ke UE4SS.log setiap kali dibuka. Biarkan mati kecuali melaporkan bug.",
    LiveReloadSeconds="Seberapa sering file ini diperiksa untuk perubahan, dalam detik. 0 mematikan pemeriksaan, dan pengaturan hanya dibaca saat game dimulai.",
)


def parse(text: str):
    """English Settings.ini -> list of (block name, comment lines, key line or None)."""
    blocks, comments = [], []
    for line in text.splitlines():
        if line.startswith(";"):
            comments.append(line)
        elif "=" in line:
            blocks.append((line.split("=", 1)[0].strip(), comments, line))
            comments = []
        elif comments:  # blank line ends the header block
            blocks.append(("header", comments, None))
            comments = []
    return blocks


def comment(text: str) -> list[str]:
    # CJK and Thai have no spaces to wrap at, so a long line stays one line; a reader still shows it whole.
    return ["; " + part for part in textwrap.wrap(text, WIDTH - 2, break_long_words=False, break_on_hyphens=False)]


def render(table: dict, blocks, english: bool = False) -> str:
    out = []
    for name, lines, key_line in blocks:
        out += lines if english else comment(table[name]) + [l for l in lines if l.startswith(MACHINE_PREFIXES)]
        out += [key_line, ""] if key_line else [""]
    return "\n".join(out).rstrip("\n") + "\n"


def main() -> None:
    blocks = parse(SOURCE.read_text(encoding="utf-8"))
    names = [b[0] for b in blocks]
    if names != BLOCKS:
        raise SystemExit(f"Assets/Settings.ini blocks {names} differ from BLOCKS {BLOCKS}: update the translations")
    OUT.mkdir(parents=True, exist_ok=True)
    # English too: the player's own Settings.ini is the file being rewritten, so it cannot be the source.
    (OUT / "en.ini").write_text(render({n: None for n in BLOCKS}, blocks, english=True), encoding="utf-8")
    for code, table in T.items():
        if sorted(table) != sorted(BLOCKS):
            raise SystemExit(f"{code}: blocks differ from {BLOCKS}")
        (OUT / f"{code}.ini").write_text(render(table, blocks), encoding="utf-8")
        print(f"wrote {code}.ini")


if __name__ == "__main__":
    main()
