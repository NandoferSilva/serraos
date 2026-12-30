// SerraOS — controles: troca uma propriedade de uma peça nativa enquanto o traje estiver ligado, e a devolve quando ele é desligado. Uma ligação
// destruída não devolve o valor: por isso o traje é sempre desligado antes de sair.
import QtQml

Binding {
    property Traje de
    when: de !== null && de.ligado && !!target
    restoreMode: Binding.RestoreBindingOrValue
}
