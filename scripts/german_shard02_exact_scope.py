# Twenty exactly bound groups. Unknown sources receive no new preservation permission.
import collections,re
import german_shard02_authority_allowances_historical_scope as authority
import german_shard02_transitions_authorities_consent_scope as transitions
import german_shard02_historical_authority_coins_treaties_scope as history
import german_shard02_historical_transitions_rates_jurisdictions_scope as jurisdictions
import german_shard02_jurisdictions_authorities_transitions_scope as administrative
import german_shard02_votes_fiscal_trademarks_competence_scope as fiscal
import german_shard02_historical_transitions_jurisdictions_scope as historical_new
import german_shard02_calendar_rates_reservations_claims_scope as calendar_new
import german_shard02_historical_duties_tax_treaty_scope as historical_169
import german_shard02_historical_claims_names_capital_scope as historical_170
import german_shard02_historical_delegations_treaties_coins_scope as historical_171
import german_shard02_historical_offices_boundaries_coins_scope as historical_172
import german_shard02_group173_historical_transitions_jurisdictions_scope as historical_173
import german_shard02_group174_historical_pensions_publications_coins_scope as historical_174
import german_shard02_group175_historical_transitions_jurisdictions_scope as historical_175
import german_shard02_group176_historical_treaties_tax_coins_scope as historical_176
import german_shard02_group177_historical_tax_coins_scope as historical_177
import german_shard02_group178_historical_pensions_coins_scope as historical_178
import german_shard02_group179_historical_transitions_coins_scope as historical_179
import german_shard02_group180_historical_jurisdictions_coins_scope as historical_180
MODULES=(authority,transitions,history,jurisdictions,administrative,fiscal,historical_new,calendar_new,historical_169,historical_170,historical_171,historical_172,historical_173,historical_174,historical_175,historical_176,historical_177,historical_178,historical_179,historical_180)
SCOPE=set().union(*(set(m.BIND) for m in MODULES))
assert len(SCOPE)==480 and sum(len(m.BIND) for m in MODULES)==480

def selected(source,mapping,lang):
 sid=mapping['sourceId'];assert sid in SCOPE
 matches=[m for m in MODULES if sid in m.BIND];assert len(matches)==1
 module=matches[0];module.bind(source,mapping,lang);return module

def preserved_proper_names(source,mapping,lang,values):
 if mapping.get('sourceId') not in SCOPE:return {}
 return selected(source,mapping,lang).preserved_proper_names(source,mapping,lang,values)

def preserved_punctuation(source,mapping):
 if mapping.get('sourceId') not in SCOPE:return {}
 return selected(source,mapping,'en').preserved_original_footnote_punctuation_markers(source,mapping)

def preserved_reviewed_nonlexical(source,mapping,lang,values):
 if mapping.get('sourceId') not in SCOPE:return {}
 module=selected(source,mapping,lang);module.integrity(source,mapping,lang,values)
 out=module.preserved_historical_address_contact_facts(source,mapping,lang,values)
 if module is transitions:out.update(module.preserved_already_target_language_fragments(source,mapping,lang,values))
 if module in (jurisdictions,fiscal,historical_new,calendar_new,historical_169,historical_170,historical_171,historical_172,historical_173,historical_174,historical_175,historical_176,historical_177,historical_178,historical_179,historical_180):out.update(module.preserved_reviewed_nonlexical_fragments(source,mapping,lang,values))
 pos={str(x['id']):i for i,x in enumerate(source['leaves'])}
 for key,value in mapping['preservedNumericListLabels'].items():
  if re.fullmatch(r'[IVXLCDM]+\.',value):
   leaf=source['leaves'][pos[key]];assert leaf['text']==values[pos[key]]==value and leaf['role']=='translatable-text' and leaf['sourceParentTag']=='enbez';assert key not in out;out[key]=value
 assert all(isinstance(k,str) for k in out);return out

def check(source,mapping,lang,values):
 module=selected(source,mapping,lang);stats=collections.Counter()
 stats['editionDateFields']=module.notice(source,mapping,lang)
 stats['actualTranslatedLexicalLeafOccurrences']=module.integrity(source,mapping,lang,values)
 stats.update(module.quantities(source,mapping,lang,values));stats.update(module.semantic(source,mapping,lang,values))
 stats['preservedTerritorialProperNamesNotNewlyTranslated']=len(preserved_proper_names(source,mapping,lang,values))
 stats['sourceBoundNonlexicalPreservationOccurrences']=len(preserved_reviewed_nonlexical(source,mapping,lang,values))
 return dict(stats)
