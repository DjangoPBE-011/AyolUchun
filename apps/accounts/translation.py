from modeltranslation.translator import  TranslationOptions,register
from apps.accounts.models import CustomUser,Interest,UserInterest,PromoCode


@register(CustomUser)
class CustomUserTranslationOptions(TranslationOptions):
    fields = ('bio',)
    

@register(Interest)
class InterestTranslationOptions(TranslationOptions):
    fields = ('name',)


# @register(UserInterest)
# class UserInterestTranslationOptions(TranslationOptions):
#     fields = ('interest',)

@register(PromoCode)
class PromoCodeTranslationOptions(TranslationOptions):
    fields = ('description',)